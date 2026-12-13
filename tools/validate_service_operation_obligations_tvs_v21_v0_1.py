#!/usr/bin/env python3
"""Independent TVS V2.1 operation audit, selected XSD only; no probes."""
from pathlib import Path
from collections import Counter
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
TVS21 = "sdk_manifest/service_operation_obligations_tvs_v21_v0.1.json"
TVS21_SCHEMA = "sdk_manifest/service_operation_obligations_tvs_v21_v0.1.schema.json"
TVS21_VALIDATOR = "tools/validate_service_operation_obligations_tvs_v21_v0_1.py"
S = "TicketValidationService"
SX, CX, EX = "IBIS-IP_TicketValidationService_V2.1.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
BLOBS = {"IBIS-IP_TicketValidationService_V2.1.xsd":"f6497e6469b82ee19b185c4de749d13a7ca60bed","IBIS-IP_common_V1.0.xsd":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c","IBIS-IP_Enumerations_V1.0.xsd":"a9bea5bc73003ed91ded8519db06c32c4067831d"}
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
FAMILIES = ("CurrentStopPoint", "Razzia", "CurrentLine", "VehicleData")
NAMES = tuple(v + f for f in FAMILIES for v in ("Get", "Subscribe", "Unsubscribe")) + ("RetrieveTripData",)
SOURCE_IDS = {"TVS_V2.1", "VDV301-2_BASE_V2.0", "VDV301-2_BASE_V2.1", "COMMON_V1.0", "VDV301-2_V1.0_DE"}
DETAILS = (([14],"3.1","Tables 1–2"),([14],"3.2",None),([14],"3.3",None),
           ([14,15],"3.4","Tables 3–4"),([15],"3.5",None),([15],"3.6",None),
           ([15],"3.7","Tables 5–6"),([16],"3.8",None),([16],"3.9",None),
           ([16],"3.10","Tables 7–8"),([16],"3.11",None),([17],"3.12",None),
           ([17],"3.13","Tables 9–11"))
ERROR_CODES = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def blob(path):
    raw = (ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typename, compositor):
    node = root.find(f"xs:complexType[@name='{typename}']/xs:{compositor}", NS)
    require(node is not None, "missing exact compositor "+typename)
    return [{"name":e.get("name"),"type":e.get("type"),"min_occurs":e.get("minOccurs","1"),
             "max_occurs":e.get("maxOccurs","1")} for e in node.findall("xs:element",NS)]

def pairlist(node):
    return [(e.get("name"),e.get("type")) for e in node.findall("xs:element",NS)]

def ref(typename, root=None):
    if typename is None:
        return None
    return dict(filename=SX if root else CX,root=root,type=typename,
                declaration_scope="service_global_element" if root else "common_type_only")

def verify_tvs21(data):
    schema=load(TVS21_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require(p["profile_id"]=="xsd:TicketValidationService@2.1:official" and p["dependency_closure"]==BLOBS,"exact authority profile")
    require(all(blob(f)==h for f,h in BLOBS.items()),"selected blob identity")
    authority=load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]
    require(all(f in authority["official"] for f in BLOBS),"official mixed-version closure")
    roots={f:ET.parse(ROOT/f).getroot() for f in BLOBS}
    x,c,e=roots[SX],roots[CX],roots[EX]
    require({n.get("schemaLocation") for n in x.findall("xs:include",NS)}=={CX,EX}
            and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX}
            and not e.findall("xs:include",NS),"exact include closure")
    require(not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"no generic common global roots")
    g=x.find("xs:group[@name='TicketValidationServiceOperations']/xs:sequence",NS)
    require(g is not None,"exact local group")
    pairs=pairlist(x)
    require(len(pairs)==6 and pairlist(g)==pairs,"six globals and six identical group locals")
    declared=[]
    pins={z["source_id"]:z["expected_sha256"] for z in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def loc(z):
        require(z["source_id"] in SOURCE_IDS and z["sha256"]==pins[z["source_id"]],"exact original source pin")
        require(z["printed_pages"] and all(type(n) is int and n>0 for n in z["printed_pages"]),"visible page locator")
    def check_locs(value):
        if isinstance(value,dict):
            if {"source_id","sha256","printed_pages","section","table"}<=set(value):
                loc(value)
            else:
                for v in value.values(): check_locs(v)
        elif isinstance(value,list):
            for v in value: check_locs(v)
    check_locs(p)
    require(p["document_source_ids"]==["TVS_V2.1"] and p["supplemental_source_ids"]==["VDV301-2_BASE_V2.0","VDV301-2_BASE_V2.1","COMMON_V1.0","VDV301-2_V1.0_DE"],"source authority separation")
    require([o["operation"] for o in p["operations"]]==list(NAMES),"13 independent operation names")
    for i,o in enumerate(p["operations"]):
        n=NAMES[i]
        verb=next(v for v in ("Get","Subscribe","Unsubscribe","Retrieve") if n.startswith(v))
        family=n[len(verb):]
        life=verb in ("Subscribe","Unsubscribe")
        retrieve=verb=="Retrieve"
        req=verb+"RequestStructure" if life else S+"."+n+"RequestStructure" if retrieve else None
        resp=verb+"ResponseStructure" if life else S+"."+n+"ResponseStructure"
        rr=S+"."+n+"Request" if retrieve else None
        sr=None if life else S+"."+n+"Response"
        require(o["request_schema_ref"]==ref(req,rr) and o["immediate_response_schema_ref"]==ref(resp,sr),"exact root/type scope "+n)
        require(o["documented_request_type"]==req and o["documented_response_type"]==resp,"documented types "+n)
        actual_roots=[z for z in (rr,sr) if z]
        require(o["xsd_structure"]==dict(service_group_members=actual_roots,service_global_elements=actual_roots,common_types=[req,resp] if life else [],get_request_default_anytype=False),"no invented root/local or anyType "+n)
        declared.extend((a,t) for a,t in ((rr,req),(sr,resp)) if a)
        require(o["request_members"]==(members(c if life else x,req,"sequence") if req else []),"request declaration "+n)
        require(o["response_members"]==members(c if life else x,resp,"choice"),"response declaration "+n)
        require(o["response_members"][-1]==dict(name="OperationErrorMessage",type="IBIS-IP.string",min_occurs="1",max_occurs="1"),"required error branch")
        require(o["transport_method"]==("GET" if verb=="Get" else "POST"),"method "+n)
        require(o["operation_kind"]==("query" if verb=="Get" else verb.lower()) and o["data_family"]==family and o["literal_inventory_name"]==n,"role and family "+n)
        require(o["interaction_role"]=="client_request_provider_immediate_response","interaction role")
        inv=o["inventory_locator"]; detail=o["detail_locator"]
        require(inv==dict(source_id="TVS_V2.1",sha256=pins["TVS_V2.1"],printed_pages=[10,12],section="2.2",table=None),"actual bilingual inventory prose")
        pages,sec,table=DETAILS[i]
        require(detail==dict(source_id="TVS_V2.1",sha256=pins["TVS_V2.1"],printed_pages=pages,section=sec,table=table),"exact detail body "+n)
        require([(a["source_id"],a["printed_pages"],a["section"]) for a in o["transport_locators"]]==[("VDV301-2_BASE_V2.0",[41,42],"4.1.1"),("VDV301-2_BASE_V2.1",[41,42,43],"4.1.1")],"base method provenance")
        require(o["obligation"]=="UNRESOLVED" and o["condition"] is None and o["review_state"]=="obligation_reviewed_unresolved","no independent support inference")
        nr=o["normative_review"]
        require(nr["independent_baseline"]=="UNRESOLVED" and nr["group_application"]==("not_a_documented_subscription_triplet" if retrieve else "conditional_shared_model_only") and not nr["client_invocation_duty_established"] and not nr["condition_false_or_unknown_fault_allowed"],"conditional group boundary")
        require(o["selection_parameters"]==(["TripRef"] if retrieve else []),"TripRef only")
        effect="subscription_create" if verb=="Subscribe" else "subscription_remove" if verb=="Unsubscribe" else "read_only"
        require(o["invocation_effect"]==effect and o["probe_policy"]==("explicit_opt_in_required" if life else "passive_only") and o["automatic_probe_allowed"] is False,"no probes and lifecycle side effects")
        require(o["unsupported_response"] is None,"no unsupported matcher")
        rc=o["response_context"]
        require(rc==dict(compositor="choice",operation_error_path="OperationErrorMessage/ErrorCode",mandatory_value_in_error_wrapper=True,operation_not_supported_enum_allowed=False,universal_unsupported_encoding_established=False,data_accepted_error_path=None,documented_missing_availability_code=None,unsupported_representation_state="UNRESOLVED"),"response boundary")
        cb=o["callback_context"]
        if verb=="Subscribe":
            require(cb["change_notification_documented"] and cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED" and cb["heartbeat_member_in_immediate_response"] is False,"no invented callback/ACK/Heartbeat")
        else: require(cb is None,"callback on subscribe only")
        require(inv in o["obligation_evidence"] and detail in o["obligation_evidence"],"operation evidence")
    require(declared==pairs,"exact global coverage")
    require(Counter(o["transport_method"] for o in p["operations"])==Counter(GET=4,POST=9),"HTTP totals")
    require(Counter(o["operation_kind"] for o in p["operations"])==Counter(query=4,subscribe=4,unsubscribe=4,retrieve=1),"role totals")
    for f in FAMILIES:
        require(Counter(o["operation_kind"] for o in p["operations"] if o["data_family"]==f)==Counter(query=1,subscribe=1,unsubscribe=1),"documented complete family "+f)
    for verb in ("Subscribe","Unsubscribe"):
        require([(a["name"],a["type"],a["min_occurs"],a["max_occurs"]) for a in members(c,verb+"RequestStructure","sequence")]==[("Client-IP-Address","IBIS-IP.string","1","1"),("ReplyPort","IBIS-IP.int","0","1"),("ReplyPath","IBIS-IP.string","0","1")],"exact generic request")
        require([(a["name"],a["type"],a["min_occurs"],a["max_occurs"]) for a in members(c,verb+"ResponseStructure","choice")]==[("Active","IBIS-IP.boolean","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"required exclusive response no Heartbeat")
    for typ,primitive in (("string","string"),("boolean","boolean"),("int","int"),("dateTime","dateTime"),("NMTOKEN","NMTOKEN")):
        require([(a["name"],a["type"],a["min_occurs"],a["max_occurs"]) for a in members(c,"IBIS-IP."+typ,"sequence")]==[("Value","xs:"+primitive,"1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"exact wrapper "+typ)
    require([(a["name"],a["type"],a["min_occurs"]) for a in members(c,"InternationalTextType","sequence")]==[("Value","xs:string","1"),("Language","xs:language","1"),("ErrorCode","ErrorCodeEnumeration","0")],"exact InternationalTextType")
    tr=p["tvs_semantic_review"]
    for typ,expected in tr["service_data_members"].items():
        require(members(x,typ,"sequence")==expected,"exact nested service structure "+typ)
    for typ,expected in tr["enum_values"].items():
        require([z.get("value") for z in e.findall(f"xs:simpleType[@name='{typ}']/xs:restriction/xs:enumeration",NS)]==expected,"exact enumeration "+typ)
    require(tr["enum_values"]["ErrorCodeEnumeration"]==ERROR_CODES and tr["enum_values"]["RouteDeviationEnumeration"]==["onroute","offroute","unknown"],"historical error/route boundary")
    require(e.find("xs:simpleType[@name='RouteDirectionEnumeration']",NS) is None,"no later enum alias")
    require(tr["selected_service_global_pairs"]==[list(a) for a in pairs] and tr["documented_families"]==list(FAMILIES) and tr["generic_subscription_operations_type_only"]==8,"profile summary")
    reg=load("audit_registry/supplemental_documentation_findings_v0.2.json")
    tvs=[a for a in reg["entries"] if a["finding_id"]=="TVS-004"]
    require(len(tvs)==1 and tvs[0]["normative_authority"]=="documentation_only" and tvs[0]["sdk_disposition"]["active_sdk_consumption"] is False,"preserve TVS-004 context only")
    require(p["service_presence"]["minimum_instances"] is None and p["service_presence"]["maximum_instances"] is None and p["service_presence"]["obligation"]=="UNRESOLVED","no deployment floor")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=13,obligations_terminal=0,obligations_unresolved=13,automatic_probes_allowed=0,obligations_reviewed=13),"exact module counts")

def test_tvs21_negative_controls(data):
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({CX:"0"*40})),
        ("candidate authority",lambda p:p.update(xsd_authority="candidate")),
        ("wrong service version",lambda p:p.update(service_version="2.2")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][1].update(operation="GetCurrentStopPoint")),
        ("later tariff rename",lambda p:p["operations"][0].update(operation="GetCurrentTariffStop")),
        ("shortened example name",lambda p:p["operations"][1].update(operation="SubscribeCurrentStop")),
        ("invented Get request root",lambda p:p["operations"][0].update(request_schema_ref={"root":S+".GetCurrentStopPointRequest"})),
        ("Get anyType",lambda p:p["operations"][0]["xsd_structure"].update(get_request_default_anytype=True)),
        ("wrong service global",lambda p:p["operations"][0]["immediate_response_schema_ref"].update(root=S+".GetCurrentTariffStopResponse")),
        ("generic subscribe wire root",lambda p:p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest")),
        ("invented service subscribe local",lambda p:p["operations"][1]["xsd_structure"]["service_group_members"].append(S+".SubscribeCurrentStopPointRequest")),
        ("generic unsubscribe response type",lambda p:p["operations"][2]["immediate_response_schema_ref"].update(type="SubscribeResponseStructure")),
        ("later request spelling",lambda p:p["operations"][1]["request_members"][2].update(name="Reply-Path")),
        ("optional client address",lambda p:p["operations"][1]["request_members"][0].update(min_occurs="0")),
        ("wrong response branch",lambda p:p["operations"][0]["response_members"][1].update(name="ErrorMessage")),
        ("optional Active",lambda p:p["operations"][1]["response_members"][0].update(min_occurs="0")),
        ("retrieve StopRef",lambda p:p["operations"][12]["request_members"][0].update(name="StopRef")),
        ("optional TripRef",lambda p:p["operations"][12]["request_members"][0].update(min_occurs="0")),
        ("retrieve GET",lambda p:p["operations"][12].update(transport_method="GET")),
        ("retrieve subscription family",lambda p:p["operations"][12].update(data_family="CurrentStopPoint")),
        ("invented inventory table",lambda p:p["operations"][0]["inventory_locator"].update(table="Table 1")),
        ("invented prose table",lambda p:p["operations"][1]["detail_locator"].update(table="Table 2")),
        ("wrong source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("substituted base",lambda p:p["operations"][0]["transport_locators"].pop(0)),
        ("mandatory Get",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional Subscribe",lambda p:p["operations"][1].update(obligation="OPTIONAL")),
        ("group unconditional",lambda p:p["operations"][1]["normative_review"].update(group_application="unconditional")),
        ("auto query",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("subscribe passive",lambda p:p["operations"][1].update(probe_policy="passive_only")),
        ("unsubscribe read only",lambda p:p["operations"][2].update(invocation_effect="read_only")),
        ("HTTP 404 unsupported",lambda p:p["operations"][0].update(unsupported_response={"status":404})),
        ("OperationNotSupported enum",lambda p:p["operations"][0]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("callback HTTP ACK",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("callback XML ACK",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback root alias",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"type":"DataAcceptedResponseStructure"})),
        ("Heartbeat injection",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("mandatory presence",lambda p:p["service_presence"].update(minimum_instances=1)),
        ("route direction enum",lambda p:p["tvs_semantic_review"]["service_data_members"][S+".VehicleDataStructure"][2].update(type="RouteDirectionEnumeration")),
        ("optional VehicleRef",lambda p:p["tvs_semantic_review"]["service_data_members"][S+".VehicleDataStructure"][1].update(min_occurs="0")),
        ("uppercase Razzia",lambda p:p["tvs_semantic_review"]["enum_values"]["TicketRazziaInformationEnumeration"].__setitem__(0,"Razzia")),
        ("Common PDF substitution",lambda p:p["tvs_semantic_review"].update(common_publication_is_executable_substitute=True)),
        ("example support floor",lambda p:p["tvs_semantic_review"].update(example_is_unconditional_support_or_omission_rule=True)),
        ("drop TVS-004",lambda p:p["tvs_semantic_review"]["documentation_findings"].clear()),
        ("future finding scope",lambda p:p["tvs_semantic_review"]["historical_findings"].append("TVS-003")),
    ]
    for name,mutate in controls:
        trial=copy.deepcopy(data); mutate(trial["profiles"][0])
        try: verify_tvs21(trial)
        except (ValueError,ValidationError): print("OK TVS V2.1 negative control rejected:",name)
        else: raise ValueError("TVS V2.1 negative control accepted: "+name)
    print(f"PASSED: TVS V2.1 13 reviewed unresolved operations; six global and six local elements; 4 GET/9 POST; 4 documented groups; {len(controls)} rejected manifest controls; no probes")

if __name__=="__main__":
    data=load(TVS21)
    verify_tvs21(data)
    test_tvs21_negative_controls(data)
