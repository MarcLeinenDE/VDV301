#!/usr/bin/env python3
"""JIS V1.0 reviewed module; independent exact-schema checks, no live operations."""
from pathlib import Path
import copy
import hashlib
import json
from collections import Counter
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
JIS10 = "sdk_manifest/service_operation_obligations_jis_v10_v0.1.json"
JIS10_SCHEMA = "sdk_manifest/service_operation_obligations_jis_v10_v0.1.schema.json"
JIS10_VALIDATOR = "tools/validate_service_operation_obligations_jis_v10_v0_1.py"
S = "JourneyInformationService"
PID = "xsd:JourneyInformationService@1.0:official"
SX, CX, EX = "IBIS-IP_JourneyInformationService_V1.0.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
BLOBS = {SX:"8c303db5a9c0548d66b90174d9c329d33092ad24",CX:"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c",EX:"a9bea5bc73003ed91ded8519db06c32c4067831d"}
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
NAMES = ["GetAllData","SubscribeAllData","UnsubscribeAllData","GetCurrentBlockRef","SubscribeCurrentBlockRef","UnsubscribeCurrentBlockRef","RetrievePartialTripSequence","RetrieveSpecificBlockInformation","RetrieveSpecificStopInformation","RetrieveSpecificTSPPointInformation","RetrieveSpecificTimingPointInformation","RetrieveSpecificGNSSPointInformation","RetrieveSpecificBeaconPointInformation","ListAllDisplayContents","ListAllLineInformation","ListAllDestinationInformation","ListAllViaPoint","ListAllAdditionalDisplayInformation","ListAllRoutes","RetrieveAllRoutesPerLine","SetBlockNumber","SetTripRef","SetDisplayContent","SetCurrentTripIndex","SetCurrentStopIndex","SetAdditionalAnnouncement","SetAdditionalTextMessage"]
PINS = {"VDV301-2_V1.0_EN":"e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7","VDV301-2_V1.0_DE":"2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75","JIS_V1.0":"424181b4932e18b6ac059843fa3978fdcc07a9c6acb553f9fbe8b71ef583da73","COMMON_V1.0":"a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf"}
ROLE = "client_request_provider_immediate_response"

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def blob(path):
    raw = (ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typ, compositor):
    node = root.find(f"xs:complexType[@name='{typ}']/xs:{compositor}", NS)
    require(node is not None, "missing type/compositor "+typ)
    return [dict(name=e.get("name"),type=e.get("type"),min_occurs=e.get("minOccurs","1"),max_occurs=e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]

def member(name, typ, minimum="1", maximum="1"):
    return dict(name=name,type=typ,min_occurs=minimum,max_occurs=maximum)

def verify_jis10(data):
    schema = load(JIS10_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p = data["profiles"][0]
    require((p["profile_id"],p["service"],p["xsd_authority"],p["dependency_closure"])==(PID,S,"official",BLOBS),"exact JIS identity")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official route")
    x,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({n.get("schemaLocation") for n in x.findall("xs:include",NS)}=={CX,EX} and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact include closure")
    require(len(x.findall("xs:complexType",NS))==44,"44 named JIS types")
    require([n.get("name") for n in x.findall("xs:group",NS)]==["JourneyInformationServiceGroup"],"one exact service group")
    group = x.find("xs:group[@name='JourneyInformationServiceGroup']/xs:sequence",NS)
    require(group is not None,"service group sequence")
    pairs = [(n.get("name"),n.get("type")) for n in x.findall("xs:element",NS)]
    group_pairs = [(n.get("name"),n.get("type")) for n in group.findall("xs:element",NS)]
    require(len(pairs)==31 and len(set(pairs))==31 and pairs==group_pairs,"31 distinct actual group/global pairs")
    require(not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"no inferred Common roots")
    require(p["historical_packaging_review"]["selected_service_global_pairs"]==[list(a) for a in pairs],"actual selected root map")
    roots = dict(pairs)
    pins={z["source_id"]:z["expected_sha256"] for z in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    require(all(pins.get(k)==v for k,v in PINS.items()),"exact original source pins")
    def check_locators(value):
        if isinstance(value,dict):
            if "source_id" in value and "printed_pages" in value:
                require(value["source_id"] in PINS and value["sha256"]==PINS[value["source_id"]],"exact locator source")
            for z in value.values(): check_locators(z)
        elif isinstance(value,list):
            for z in value: check_locators(z)
    check_locators(p)
    aux=load("audit_registry/jis_v10_supplementary_sources_v0.1.json")
    require(aux["policy"]["guidance_review_complete"] is True and aux["policy"]["audit_ready"] is False and aux["sources"][0]["state"]=="PIN_VERIFIED_SUPPLEMENTARY_GUIDANCE","supplementary source not primary authority")
    enums=[z.get("value") for z in e.findall("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration",NS)]
    require(enums==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"exact error enum, no OperationNotSupported")
    require(members(c,"IBIS-IP.string","sequence")==[member("Value","xs:string"),member("ErrorCode","ErrorCodeEnumeration","0")],"error wrapper required Value")
    require(members(c,"DataAcceptedResponseDataStructure","sequence")==[member("TimeStamp","IBIS-IP.dateTime"),member("DataAccepted","IBIS-IP.boolean"),member("ErrorCode","ErrorCodeEnumeration","0"),member("ErrorInformation","IBIS-IP.string","0")],"Set acknowledgement content, not successful acceptance guarantee")
    require([o["operation"] for o in p["operations"]]==NAMES,"27 exact documented operations")
    seen=[]
    for o in p["operations"]:
        n=o["operation"]
        verb=next(v for v in ("Get","Subscribe","Unsubscribe","Retrieve","List","Set") if n.startswith(v))
        lifecycle=verb in ("Subscribe","Unsubscribe")
        mutation=verb=="Set"
        has_body=verb not in ("Get","List")
        req=o["request_schema_ref"]
        resp=o["immediate_response_schema_ref"]
        expected_req=verb+"RequestStructure" if lifecycle else S+"."+n+"RequestStructure" if has_body else None
        expected_resp=verb+"ResponseStructure" if lifecycle else "DataAcceptedResponseStructure" if mutation else S+"."+("ListAllRoutes" if n=="RetrieveAllRoutesPerLine" else n)+"ResponseStructure"
        require(o["documented_request_type"]==expected_req and o["documented_response_type"]==expected_resp,"documented request/response types "+n)
        require((req is not None)==has_body and o["transport_method"]==("POST" if has_body else "GET"),"exact body/HTTP role "+n)
        if req:
            require(req["type"]==expected_req,"request type "+n)
            require(o["request_members"]==members(c if lifecycle else x,expected_req,"sequence"),"exact request members "+n)
        else:
            require(o["request_members"]==[],"no Get/List request body "+n)
        require(resp["type"]==expected_resp,"response type "+n)
        require(o["response_members"]==members(c if lifecycle or mutation else x,expected_resp,"choice"),"exact response choice "+n)
        actual=[]
        common=[]
        for a in (req,resp):
            if a is None: continue
            if a["type"].startswith(S+"."):
                expected_root=S+"."+n+("Request" if a is req else "Response")
                require(a["filename"]==SX and a["root"]==expected_root and a["declaration_scope"]=="service_global_element" and roots.get(expected_root)==a["type"],"actual global reference "+n)
                actual.append(expected_root)
                seen.append(expected_root)
            else:
                require(a["filename"]==CX and a["root"] is None and a["declaration_scope"]=="common_type_only","generic type only "+n)
                common.append(a["type"])
        require(o["xsd_structure"]==dict(service_group_members=actual,service_global_elements=actual,common_types=common,get_request_default_anytype=False),"exact structural mapping "+n)
        require(o["selection_parameters"]==([a["name"] for a in o["request_members"]] if verb=="Retrieve" else []),"selection is distinct from state mutation "+n)
        require(o["probe_policy"]==("explicit_opt_in_required" if lifecycle or mutation else "passive_only") and not o["automatic_probe_allowed"],"no automated mutation or query "+n)
        require(o["invocation_effect"]==("journey_state_mutation" if mutation else "subscription_create" if verb=="Subscribe" else "subscription_remove" if verb=="Unsubscribe" else "read_only"),"exact invocation effect "+n)
        require(o["obligation"]=="UNRESOLVED" and o["condition"] is None and o["unsupported_response"] is None,"no invented duty/waiver "+n)
        require(o["interaction_role"]==ROLE and o["normative_review"]["group_application"]==("conditional_shared_model_only" if verb in ("Get","Subscribe","Unsubscribe") else "not_a_documented_subscription_triplet"),"group application not inferred "+n)
        require(o["response_context"]["data_accepted_error_path"]==("DataAcceptedResponseData/ErrorCode" if mutation else None),"Set ack separate "+n)
        cb=o["callback_context"]
        if verb=="Subscribe":
            require(cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED" and cb["heartbeat_member_in_immediate_response"] is False,"no invented callback/heartbeat")
        else: require(cb is None,"no callback on other role")
    require(seen==[n for n,_ in pairs],"31 roots covered once without alias")
    require(Counter(o["operation_kind"] for o in p["operations"])==Counter(query=2,subscribe=2,unsubscribe=2,retrieve=8,list=6,state_change=7),"operation kind counts")
    require(Counter(o["transport_method"] for o in p["operations"])==Counter(GET=8,POST=19),"HTTP count")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=27,obligations_terminal=0,obligations_unresolved=27,automatic_probes_allowed=0,obligations_reviewed=27),"derived counts")
    require(members(x,S+".AllLineInformationData","sequence")[-1]==member("LineInformation","LineInformationStructure"),"JIS-003 single member")
    require(members(x,S+".RetrievePartialTripSequenceRequestStructure","sequence")==[member("StartingTripIndex","IBIS-IP.int"),member("NumberOfTrips","IBIS-IP.int")],"JIS-009 wrappers")
    require(members(x,S+".RetrieveSpecificBlockInformationResponseStructure","choice")[0]==member("SpecificBlockInformationData",S+".DataContent"),"JIS-010 DataContent")
    require(members(x,S+".ListAllViaPointResponseStructure","choice")[0]==member("AllViaPointData",S+".AllViaPointData"),"JIS-006 exact name")
    require(members(x,S+".ListAllAdditionalDisplayInformationResponseStructure","choice")[0]==member("AllAdditionalDisplayInformation",S+".AllAdditionalDisplayInformationData"),"JIS-007 exact name")
    require(members(x,S+".ListAllRoutesResponseStructure","choice")[0]==member("AllRouteData",S+".AllRoutesData"),"JIS-008 exact type")
    require(members(x,S+".RetrieveSpecificGNSSPointInformationResponseStructure","choice")[0]==member("SpecificGNSSPointInformation",S+".SpecificGNSSPointInformationData"),"JIS-005 element/type distinction")
    require(members(x,S+".RetrieveAllRoutesPerLineRequestStructure","sequence")==[member("LineRef","IBIS-IP.NMTOKEN")],"JIS-004 LineRef not SetBlockNumber")

def test_jis10_negative_controls(data):
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({EX:"0"*40})),
        ("V1.1 alias",lambda p:p.update(profile_id="xsd:JourneyInformationService@1.1:official")),
        ("wrong authority",lambda p:p.update(xsd_authority="candidate")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][3].update(operation="GetAllData")),
        ("invented SetData",lambda p:p["operations"][20].update(operation="SetData")),
        ("generic subscribe root",lambda p:p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest")),
        ("invented Set response root",lambda p:p["operations"][20]["immediate_response_schema_ref"].update(root=S+".SetBlockNumberResponse")),
        ("Get request body",lambda p:p["operations"][0].update(request_schema_ref=p["operations"][6]["request_schema_ref"])),
        ("wrong Retrieve HTTP",lambda p:p["operations"][6].update(transport_method="GET")),
        ("List HTTP POST",lambda p:p["operations"][13].update(transport_method="POST")),
        ("Set safe read",lambda p:p["operations"][20].update(invocation_effect="read_only")),
        ("Set passive",lambda p:p["operations"][20].update(probe_policy="passive_only")),
        ("Subscribe passive",lambda p:p["operations"][1].update(probe_policy="passive_only")),
        ("Unsubscribe passive",lambda p:p["operations"][2].update(probe_policy="passive_only")),
        ("automatic query",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("mandatory Get",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional Set",lambda p:p["operations"][20].update(obligation="OPTIONAL")),
        ("inferred condition",lambda p:p["operations"][1].update(condition={"fact":"confirmed_support","equals":True})),
        ("unsupported 404",lambda p:p["operations"][0].update(unsupported_response={"status":404})),
        ("unsupported enum",lambda p:p["operations"][0]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("callback XML ACK",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback HTTP ACK",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("callback payload alias",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"type":"DataAcceptedResponseStructure"})),
        ("heartbeat import",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("Retrieve group",lambda p:p["operations"][6]["normative_review"].update(group_application="conditional_shared_model_only")),
        ("List group",lambda p:p["operations"][13]["normative_review"].update(group_application="conditional_shared_model_only")),
        ("Set group",lambda p:p["operations"][20]["normative_review"].update(group_application="conditional_shared_model_only")),
        ("wrong shared response type",lambda p:p["operations"][19]["immediate_response_schema_ref"].update(type=S+".RetrieveAllRoutesPerLineResponseStructure")),
        ("shared root alias",lambda p:p["operations"][19]["immediate_response_schema_ref"].update(root=S+".ListAllRoutesResponse")),
        ("wrong partial primitive",lambda p:p["operations"][6]["request_members"][0].update(type="xs:int")),
        ("missing Retrieve count",lambda p:p["operations"][6]["selection_parameters"].pop()),
        ("wrong block response type",lambda p:p["operations"][7]["response_members"][0].update(type=S+".Data")),
        ("wrong GNSS element",lambda p:p["operations"][11]["response_members"][0].update(name="SpecificGNSSPointInformationData")),
        ("wrong ViaPoint element",lambda p:p["operations"][16]["response_members"][0].update(name="AllViapointInformationData")),
        ("wrong AdditionalDisplay element",lambda p:p["operations"][17]["response_members"][0].update(name="AllAdditionalDisplayInformationData")),
        ("wrong Routes type",lambda p:p["operations"][18]["response_members"][0].update(type=S+".AllRouteData")),
        ("wrong per-line selector",lambda p:p["operations"][19]["request_members"][0].update(name="BlockRef")),
        ("wrong DE source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("wrong EN locator",lambda p:p["operations"][21]["historical_inventory_locator"].update(printed_pages=[71])),
        ("inferred presence",lambda p:p["service_presence"].update(minimum_instances=1)),
        ("singleton",lambda p:p["service_presence"].update(maximum_instances=1)),
        ("2014 DE original fabricated",lambda p:p["normative_scope_review"]["translation_limitation"].update(german_2014_original_confirmed=True)),
        ("aggregate adapter invented",lambda p:p["historical_packaging_review"].update(aggregate_root_adapter_inferred=True)),
        ("later Common substitution",lambda p:p["historical_packaging_review"].update(common_publication_is_executable_substitute=True)),
        ("Set accepted response mistaken as callback",lambda p:p["operations"][20].update(callback_context=p["operations"][1]["callback_context"])),
    ]
    require(len(controls)==46,"negative control inventory")
    for name,mutate in controls:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_jis10(trial)
        except (ValueError,ValidationError): print("OK JIS V1.0 negative control rejected:",name)
        else: raise ValueError("JIS V1.0 negative control accepted: "+name)
    print("PASSED: JIS V1.0 27 reviewed unresolved operations; 31 global/group roots; 44 named types; 8 GET/19 POST; 46 rejected controls; no probes")

if __name__=="__main__":
    data=load(JIS10)
    verify_jis10(data)
    test_jis10_negative_controls(data)
