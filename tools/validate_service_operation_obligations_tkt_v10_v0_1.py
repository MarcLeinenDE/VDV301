#!/usr/bin/env python3
"""Ticketing V1.0 standalone reviewed operation module; no live invocation."""
from pathlib import Path
import copy
import hashlib
import json
from collections import Counter
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
TKT10 = "sdk_manifest/service_operation_obligations_tkt_v10_v0.1.json"
TKT10_SCHEMA = "sdk_manifest/service_operation_obligations_tkt_v10_v0.1.schema.json"
TKT10_VALIDATOR = "tools/validate_service_operation_obligations_tkt_v10_v0_1.py"
S = "TicketingService"
PID = "xsd:TicketingService@1.0:official"
SX, CX, EX = "IBIS-IP_TicketInformationService_V1.0.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
BLOBS = {"IBIS-IP_TicketInformationService_V1.0.xsd":"3fda66d872ab0d1c511247f13e715cf3ad56afe7","IBIS-IP_common_V1.0.xsd":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c","IBIS-IP_Enumerations_V1.0.xsd":"a9bea5bc73003ed91ded8519db06c32c4067831d"}
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
NAMES = ["SetRazzia","GetCurrentTariffInformation","SubscribeCurrentTariffInformation","UnsubscribeCurrentTariffInformation","RetrieveTariffInformation","ValidateTicket","GetValidationResult","SubscribeValidationResult","UnsubscribeValidationResult"]
PINS = {"TICKETING_V1.0":"96241226c7a25b0384527dd3de5fcd9448c8e75f38bfb4ffd7b607680bfc6b43","VDV301-2_V1.0_EN":"e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7","VDV301-2_V1.0_DE":"2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75","COMMON_V1.0":"a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf"}
ROOT_PAIRS = [["TicketingService.SetRazziaRequest","TicketingService.SetRazziaRequestStructure"],["TicketingService.GetTariffInformationResponse","TicketingService.GetTariffInformationResponseStructure"],["TicketingService.RetrieveTariffInformationRequest","TicketingService.RetrieveTariffInformationRequestStructure"],["TicketingService.RetrieveTariffInformationResponse","TicketingService.GetTariffInformationResponseStructure"],["TicketingService.ValidateTicketRequest","TicketingService.ValidateTicketRequestStructure"],["TicketingService.ValidateTicketResponse","TicketingService.ValidateTicketResponseStructure"],["TicketingService.GetValidationResult","TicketingService.GetValidationResultResponseStructure"]]
FAMILIES = {"CurrentTariffInformation", "ValidationResult"}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def blob(path):
    raw = (ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(doc, typ, compositor):
    node = doc.find(f"xs:complexType[@name='{typ}']/xs:{compositor}", NS)
    require(node is not None, "missing type/compositor "+typ)
    out = []
    for item in node:
        if item.tag == "{"+NS["xs"]+"}element":
            out.append(dict(name=item.get("name"),type=item.get("type"),min_occurs=item.get("minOccurs","1"),max_occurs=item.get("maxOccurs","1")))
        elif item.tag == "{"+NS["xs"]+"}group":
            require(item.get("minOccurs","1")=="1" and item.get("maxOccurs","1")=="1", "only mandatory group flattened")
            group = doc.find(f"xs:group[@name='{item.get('ref')}']/xs:sequence", NS)
            require(group is not None,"exact group")
            out.extend(dict(name=e.get("name"),type=e.get("type"),min_occurs=e.get("minOccurs","1"),max_occurs=e.get("maxOccurs","1")) for e in group)
        else:
            require(False,"unexpected particle "+item.tag)
    return out

def verify_tkt10(data):
    schema = load(TKT10_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p = data["profiles"][0]
    require((p["profile_id"],p["service"],p["xsd_authority"],p["dependency_closure"])==(PID,S,"official",BLOBS),"exact Ticketing identity")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official route")
    x,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({n.get("schemaLocation") for n in x.findall("xs:include",NS)}=={CX,EX} and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact include closure")
    pairs=[[n.get("name"),n.get("type")] for n in x.findall("xs:element",NS)]
    group=x.find("xs:group[@name='TicketingServiceGroup']/xs:sequence",NS)
    require(pairs==ROOT_PAIRS==[[n.get("name"),n.get("type")] for n in group],"seven exact distinct root/group pairs")
    require(len(x.findall("xs:complexType",NS))==9,"selected named type count")
    require(not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"no synthesized Common root")
    require(p["historical_packaging_review"]["selected_service_global_pairs"]==pairs==p["historical_packaging_review"]["original_aggregate_service_global_pairs"],"reviewed historical map")
    roots=dict(pairs)
    pins={z["source_id"]:z["expected_sha256"] for z in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    require(all(pins.get(k)==v for k,v in PINS.items()),"exact source pins")
    def check_locators(v):
        if isinstance(v,dict):
            if "source_id" in v and "printed_pages" in v:
                require(v["source_id"] in PINS and v["sha256"]==PINS[v["source_id"]],"exact locator")
            for z in v.values(): check_locators(z)
        elif isinstance(v,list):
            for z in v: check_locators(z)
    check_locators(p)
    enum=lambda typ:[z.get("value") for z in e.findall(f"xs:simpleType[@name='{typ}']/xs:restriction/xs:enumeration",NS)]
    require(enum("TicketRazziaInformationEnumeration")==["razzia","norazzia"] and enum("TicketValidationEnumeration")==["valid","notvalid","NoCard"],"exact ticket enums")
    require(enum("ErrorCodeEnumeration")==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"exact V1.0 error enum")
    require([o["operation"] for o in p["operations"]]==NAMES,"nine exact documented operations")
    seen=[]
    for o in p["operations"]:
        n=o["operation"]
        req,resp=o["request_schema_ref"],o["immediate_response_schema_ref"]
        lifecycle=n.startswith(("Subscribe","Unsubscribe"))
        query=n.startswith("Get")
        verb="Unsubscribe" if n.startswith("Unsubscribe") else "Subscribe"
        expected_req=None if query else verb+"RequestStructure" if lifecycle else S+"."+n+"RequestStructure"
        expected_resp=verb+"ResponseStructure" if lifecycle else "DataAcceptedResponseStructure" if n=="SetRazzia" else S+".GetTariffInformationResponseStructure" if n in ("GetCurrentTariffInformation","RetrieveTariffInformation") else S+"."+n+"ResponseStructure"
        require(o["transport_method"]==("GET" if query else "POST") and (req is None)==query,"HTTP body "+n)
        require((req["type"] if req else None)==expected_req and resp["type"]==expected_resp,"exact selected request/response types "+n)
        actual=[]; common=[]
        for a in (req,resp):
            if a is None: continue
            if a["type"].startswith(S+"."):
                expected_root=S+"."+("GetTariffInformationResponse" if n=="GetCurrentTariffInformation" else "GetValidationResult" if n=="GetValidationResult" else n+("Request" if a is req else "Response"))
                require(a["filename"]==SX and a["root"]==expected_root and a["declaration_scope"]=="service_global_element" and roots.get(expected_root)==a["type"],"exact root "+n)
                actual.append(expected_root); seen.append(expected_root)
            else:
                require(a["filename"]==CX and a["root"] is None and a["declaration_scope"]=="common_type_only","Common type only "+n)
                common.append(a["type"])
        require(o["xsd_structure"]==dict(service_group_members=actual,service_global_elements=actual,common_types=common,get_request_default_anytype=False),"exact structural mapping "+n)
        require(o["request_members"]==(members(c if lifecycle else x,expected_req,"sequence") if req else []),"request members "+n)
        require(o["response_members"]==members(c if lifecycle or n=="SetRazzia" else x,expected_resp,"choice"),"response members "+n)
        require(o["selection_parameters"]==(["TripRef","LineRef","StopRef"] if n=="RetrieveTariffInformation" else []),"selection context")
        require(o["obligation"]=="UNRESOLVED" and o["condition"] is None and o["unsupported_response"] is None and not o["automatic_probe_allowed"],"no inferred duty or probe")
        effect="ticket_sale_validation_availability_mutation" if n=="SetRazzia" else "ticket_validation_or_invalidation" if n=="ValidateTicket" else "subscription_create" if n.startswith("Subscribe") else "subscription_remove" if n.startswith("Unsubscribe") else "read_only"
        require(o["invocation_effect"]==effect and o["probe_policy"]==("passive_only" if effect=="read_only" else "explicit_opt_in_required"),"side-effect guard "+n)
        require(o["normative_review"]["group_application"]==("conditional_shared_model_only" if query or lifecycle else "not_a_documented_subscription_triplet"),"conditional family only")
        require(o["response_context"]["data_accepted_error_path"]==("DataAcceptedResponseData/ErrorCode" if n=="SetRazzia" else None),"ack context")
        cb=o["callback_context"]
        if n.startswith("Subscribe"):
            require(cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED" and cb["heartbeat_member_in_immediate_response"] is False,"no invented callback or Heartbeat")
        else: require(cb is None,"no callback on other role")
    require(seen==[n for n,_ in pairs],"seven roots covered once")
    require(Counter(o["transport_method"] for o in p["operations"])==Counter(GET=2,POST=7),"HTTP totals")
    require(Counter(o["operation_kind"] for o in p["operations"])==Counter(query=2,subscribe=2,unsubscribe=2,retrieve=1,state_change=2),"operation totals")
    require({o["data_family"] for o in p["operations"] if o["operation_kind"] in ("query","subscribe","unsubscribe")}==FAMILIES,"two documented families")
    require(all(Counter(o["operation_kind"] for o in p["operations"] if o["data_family"]==family)==Counter(query=1,subscribe=1,unsubscribe=1) for family in FAMILIES),"complete documented triplets")
    require(p["operations"][4]["historical_documented_response_type"]==S+".RetrieveTariffInformationResponseStructure" and p["operations"][4]["documented_response_type"]==S+".GetTariffInformationResponseStructure","TKT-013 separate literal and actual")
    require(p["operations"][6]["documented_response_type"]==S+".ValidationResultStructure" and p["operations"][8]["documented_response_type"]=="SubscribeResponseStructure","TKT-005/003 literal overview retained")
    gr=x.find("xs:complexType[@name='TicketingService.ValidateTicketResponseDataStructure']/xs:sequence/xs:group[@ref='CardApplikationValidation']",NS)
    require(gr is not None and gr.get("minOccurs")=="0" and gr.get("maxOccurs","1")=="1","optional whole application group")
    require(p["ticketing_semantic_review"]["external_codes"]["state"]=="UNRESOLVED" and p["ticketing_semantic_review"]["semantic_consistency"]["xsd_result_unchanged"],"semantic and external boundary")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=9,obligations_terminal=0,obligations_unresolved=9,automatic_probes_allowed=0,obligations_reviewed=9),"exact counts")

def test_tkt10_negative_controls(data):
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({EX:"0"*40})),
        ("filename alias",lambda p:p.update(service="TicketInformationService")),
        ("wrong authority",lambda p:p.update(xsd_authority="candidate")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][3].update(operation="GetCurrentTariffInformation")),
        ("invented Set response root",lambda p:p["operations"][0]["immediate_response_schema_ref"].update(root=S+".SetRazziaResponse")),
        ("wrong Get root",lambda p:p["operations"][1]["immediate_response_schema_ref"].update(root=S+".GetCurrentTariffInformationResponse")),
        ("generic subscribe root",lambda p:p["operations"][2]["request_schema_ref"].update(root="SubscribeRequest")),
        ("wrong unsubscribe type",lambda p:p["operations"][8]["immediate_response_schema_ref"].update(type="SubscribeResponseStructure")),
        ("Retrieve alias root",lambda p:p["operations"][4]["immediate_response_schema_ref"].update(root=S+".GetTariffInformationResponse")),
        ("Retrieve literal PDF type",lambda p:p["operations"][4]["immediate_response_schema_ref"].update(type=S+".RetrieveTariffInformationResponseStructure")),
        ("GetValidationResult invented root",lambda p:p["operations"][6]["immediate_response_schema_ref"].update(root=S+".GetValidationResultResponse")),
        ("GetValidationResult PDF type",lambda p:p["operations"][6]["immediate_response_schema_ref"].update(type=S+".ValidationResultStructure")),
        ("Get body",lambda p:p["operations"][1].update(request_schema_ref=p["operations"][4]["request_schema_ref"])),
        ("Retrieve GET",lambda p:p["operations"][4].update(transport_method="GET")),
        ("ValidateTicket read only",lambda p:p["operations"][5].update(invocation_effect="read_only")),
        ("SetRazzia passive",lambda p:p["operations"][0].update(probe_policy="passive_only")),
        ("ValidateTicket passive",lambda p:p["operations"][5].update(probe_policy="passive_only")),
        ("automatic query",lambda p:p["operations"][1].update(automatic_probe_allowed=True)),
        ("mandatory Get",lambda p:p["operations"][1].update(obligation="MANDATORY")),
        ("optional ValidateTicket",lambda p:p["operations"][5].update(obligation="OPTIONAL")),
        ("unsupported 404",lambda p:p["operations"][1].update(unsupported_response={"status":404})),
        ("unsupported enum",lambda p:p["operations"][1]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("callback XML ACK",lambda p:p["operations"][2]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback HTTP ACK",lambda p:p["operations"][7]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("Heartbeat import",lambda p:p["operations"][2]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("callback payload alias",lambda p:p["operations"][2]["callback_context"].update(payload_schema_ref={"type":"DataAcceptedResponseStructure"})),
        ("Retrieve triplet",lambda p:p["operations"][4].update(data_family="CurrentTariffInformation")),
        ("wrong error child",lambda p:p["operations"][5]["response_members"][1].update(name="ErrorMessage")),
        ("group name as type",lambda p:p["operations"][5]["request_members"][3].update(type="CardTicketDataBlocks")),
        ("block count optional",lambda p:p["operations"][5]["request_members"][2].update(min_occurs="0")),
        ("mandatory app group",lambda p:p["ticketing_semantic_review"]["application_group"].update(min_occurs="1")),
        ("group wrapper",lambda p:p["ticketing_semantic_review"]["application_group"].update(serialized_wrapper=True)),
        ("count rule changes XSD result",lambda p:p["ticketing_semantic_review"]["semantic_consistency"].update(xsd_result_unchanged=False)),
        ("external code authority guessed",lambda p:p["ticketing_semantic_review"]["external_codes"].update(verified_historical_code_list=True)),
        ("uppercase Valid accepted",lambda p:p["ticketing_semantic_review"]["enum_values"]["TicketValidationEnumeration"].__setitem__(0,"Valid")),
        ("wrong pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("mandatory presence",lambda p:p["service_presence"].update(minimum_instances=1)),
        ("historical adapter inferred",lambda p:p["historical_packaging_review"].update(aggregate_root_adapter_inferred=True)),
        ("later Common substitution",lambda p:p["historical_packaging_review"].update(common_publication_is_executable_substitute=True))
    ]
    require(len(controls)==40,"negative inventory")
    for name, mutate in controls:
        trial=copy.deepcopy(data); mutate(trial["profiles"][0])
        try: verify_tkt10(trial)
        except (ValueError,ValidationError): print("OK TKT V1.0 negative control rejected:",name)
        else: raise ValueError("TKT V1.0 negative control accepted: "+name)
    print("PASSED: TKT V1.0 9 reviewed unresolved operations; seven roots; 2 GET/7 POST; 40 rejected manifest controls; no probes")

if __name__=="__main__":
    data=load(TKT10)
    verify_tkt10(data)
    test_tkt10_negative_controls(data)
