#!/usr/bin/env python3
"""Independent PCS V1.0 selected-profile and historical-source audit gate."""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
PCS10 = "sdk_manifest/service_operation_obligations_pcs_v10_v0.1.json"
PCS10_SCHEMA = "sdk_manifest/service_operation_obligations_pcs_v10_v0.1.schema.json"
PCS10_VALIDATOR = "tools/validate_service_operation_obligations_pcs_v10_v0_1.py"
S = "PassengerCountingService"
PID = "xsd:PassengerCountingService@1.0:official"
SX, CX, EX = "IBIS-IP_PassengerCountingService_V1.0.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
BLOBS = {SX:"4161872be76740abfdd1cddf96f8a736333fc8be", CX:"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c", EX:"a9bea5bc73003ed91ded8519db06c32c4067831d"}
P, EN, DE, COMMON = "PCS_V1.0", "VDV301-2_V1.0_EN", "VDV301-2_V1.0_DE", "COMMON_V1.0"
PINS = {P:"372be7a5d39c72e4bf405e3058f5af3d809eb611ac3548b70c526788d364c402", EN:"e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7", DE:"2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75", COMMON:"a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf"}
ROLE = "client_request_provider_immediate_response"
GLOBALS = {S+"."+n:S+"."+n+"Structure" for n in ("GetAllDataResponse","RetrieveSpecificDoorDataRequest","RetrieveSpecificDoorDataResponse","SetCounterDataRequest")}
SPECS = (
    ("GetAllData","query","AllData",None,S+".GetAllDataResponseStructure",10,"1.3","Tables 2–3",85,"9.8.2","Tables 96–97",[],"read_only"),
    ("SubscribeAllData","subscribe","AllData","SubscribeRequestStructure","SubscribeResponseStructure",10,"1.4",None,85,"9.8.3",None,[],"subscription_create"),
    ("UnsubscribeAllData","unsubscribe","AllData","UnsubscribeRequestStructure","UnsubscribeResponseStructure",10,"1.5",None,86,"9.8.4",None,[],"subscription_remove"),
    ("RetrieveSpecificDoorData","retrieve","SpecificDoorData",S+".RetrieveSpecificDoorDataRequestStructure",S+".RetrieveSpecificDoorDataResponseStructure",11,"1.6","Tables 4–6",86,"9.8.5","Tables 98–100",["DoorID"],"read_only"),
    ("SetCounterData","counter_mutation","CounterData",S+".SetCounterDataRequestStructure","DataAcceptedResponseStructure",11,"1.7","Table 7",86,"9.8.6","Table 101",["DoorSetList"],"counter_set_or_reset"),
)
def load(p):
    return json.loads((ROOT/p).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok: raise ValueError(message)

def blob(p):
    raw=(ROOT/p).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typ, compositor):
    node=root.find(f"xs:complexType[@name='{typ}']/xs:{compositor}",NS)
    require(node is not None, "missing type/compositor "+typ)
    return [(e.get("name"),e.get("type"),e.get("minOccurs","1"),e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]

def enum(root, name):
    return [e.get("value") for e in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]

def loc(source,pages,section,table=None):
    return dict(source_id=source,sha256=PINS[source],printed_pages=pages,section=section,table=table)

def ref_type(typ,name):
    if typ is None: return None
    return dict(filename=SX if typ.startswith(S+".") else CX,root=name if name in GLOBALS else None,type=typ,declaration_scope="global_element" if name in GLOBALS else "common_type_only")

def verify_pcs10(data):
    schema=load(PCS10_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require((p["profile_id"],p["service"],p["service_version"],p["xsd_authority"],p["service_xsd"],p["service_xsd_blob"],p["dependency_closure"])==(PID,S,"1.0","official",SX,BLOBS[SX],BLOBS),"exact PCS V1.0 identity")
    require(p["document_source_ids"]==[P,EN] and p["supplemental_source_ids"]==[DE,COMMON,"VDV301-2_BASE_V2.0"],"historical publication scope")
    require(all(blob(f)==h for f,h in BLOBS.items()),"selected blob pins")
    auth=load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]
    require(all(f in auth["official"] for f in BLOBS),"official route")
    s,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({x.get("schemaLocation") for x in s.findall("xs:include",NS)}=={CX,EX} and {x.get("schemaLocation") for x in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact closure")
    require({x.get("name"):x.get("type") for x in s.findall("xs:element",NS)}==GLOBALS and not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"four globals only")
    group=s.find("xs:group[@name='PassengerCountingServiceGroup']/xs:sequence",NS)
    require(group is not None and [(x.get("name"),x.get("type")) for x in group.findall("xs:element",NS)]==list(GLOBALS.items()),"four local group declarations only")
    require({x.get("name") for x in s.findall("xs:complexType",NS)}==set(GLOBALS.values())|{S+".AllDataStructure",S+".SpecificDoorDataStructure"} and not s.findall("xs:simpleType",NS),"exact six payload types, no counting control types")
    require(enum(e,"ErrorCodeEnumeration")==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"no OperationNotSupported")
    require(enum(e,"DoorCountingObjectClassEnumeration")==["Adult","Child","Bike","WheelChair","Pram","Unidentified","Other"],"exact object lexemes")
    require(enum(e,"DoorCountingQualityEnumeration")==["Defect","Regular","Sabotage","Other"],"exact quality lexemes")
    require(members(c,"IBIS-IP.string","sequence")==[("Value","xs:string","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"exact error wrapper")
    for verb in ("Subscribe","Unsubscribe"):
        require(members(c,verb+"RequestStructure","sequence")==[("Client-IP-Address","IBIS-IP.string","1","1"),("ReplyPort","IBIS-IP.int","0","1"),("ReplyPath","IBIS-IP.string","0","1")],"exact shared request")
        require(members(c,verb+"ResponseStructure","choice")==[("Active","IBIS-IP.boolean","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"choice no Heartbeat")
    require(members(c,"DataAcceptedResponseStructure","choice")==[("DataAcceptedResponseData","DataAcceptedResponseDataStructure","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"exact generic choice")
    require(members(c,"DataAcceptedResponseDataStructure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),("DataAccepted","IBIS-IP.boolean","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1"),("ErrorInformation","IBIS-IP.string","0","1")],"exact ack data")
    require(members(c,"DoorCountingStructure","sequence")==[("ObjectClass","DoorCountingObjectClassEnumeration","1","1"),("In","IBIS-IP.int","1","1"),("Out","IBIS-IP.int","1","1"),("CountQuality","DoorCountingQualityEnumeration","0","1")],"quality optional")
    require(members(c,"DoorCountingListStructure","sequence")==[("DoorID","IBIS-IP.NMTOKEN","1","1"),("CountSet","DoorCountingStructure","1","unbounded")],"exact count list")
    require(members(c,"DoorInformationStructure","sequence")==[("DoorID","IBIS-IP.NMTOKEN","1","1"),("Count","DoorCountingStructure","1","unbounded"),("State","DoorStateStructure","0","1")],"exact door info")
    require(members(s,S+".GetAllDataResponseStructure","choice")==[("AllData",S+".AllDataStructure","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"exact Get choice")
    require(members(s,S+".AllDataStructure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),("CountingData","DoorInformationStructure","0","unbounded")],"all-data list")
    require(members(s,S+".RetrieveSpecificDoorDataRequestStructure","sequence")==[("DoorID","IBIS-IP.NMTOKEN","1","1")],"one required DoorID, annotation not authority")
    require(members(s,S+".RetrieveSpecificDoorDataResponseStructure","choice")==[("SpecificDoorData",S+".SpecificDoorDataStructure","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"exact Retrieve choice")
    require(members(s,S+".SpecificDoorDataStructure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),("CountingData","DoorInformationStructure","1","1")],"one specific door")
    require(members(s,S+".SetCounterDataRequestStructure","sequence")==[("DoorSetList","DoorCountingListStructure","1","unbounded")],"mutating count set")
    pins={x["source_id"]:x["expected_sha256"] for x in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    require(all(pins[k]==v for k,v in PINS.items()),"exact source pins")
    inv=loc(P,[9],"1.2 Operations of the PassengerCountingService","Table 1")
    hist=loc(EN,[85],"9.8.1","Table 95")
    purpose=[loc(P,[7],"1.1 Aufgaben des Dienstes und die Nutzung"),loc(P,[8],"1.1 Tasks of the Service and its Usage"),loc(EN,[84],"9.8 PassengerCountingService")]
    convention=[loc(DE,[35,36],"4.1.3 Konvention zu Get/Subscribe/Unsubscribe"),loc(EN,[36],"6.1.3 Conventions for Get/Subscribe/Unsubscribe")]
    scope=loc(DE,[39,40],"5.1.2")
    transport=[loc(DE,[29,30],"4.1.1"),loc(EN,[31,32],"6.1.1")]
    require([r["operation"] for r in p["operations"]]==[a[0] for a in SPECS],"five original operations only")
    for row,spec in zip(p["operations"],SPECS):
        name,kind,family,req,resp,page,sec,tab,hpage,hsec,htab,selection,effect=spec
        names=[S+"."+name+"Request",S+"."+name+"Response"]
        declared=[n for n in names if n in GLOBALS]
        detail=loc(P,[page],sec,tab)
        historical=loc(EN,[hpage],hsec,htab)
        require((row["interaction_role"],row["operation_kind"],row["data_family"],row["invocation_effect"])==(ROLE,kind,family,effect),"exact role/family/effect")
        require((row["inventory_locator"],row["detail_locator"],row["historical_inventory_locator"],row["historical_detail_locator"],row["literal_inventory_name"])==(inv,detail,hist,historical,name),"exact independent publication locators")
        require((row["documented_request_type"],row["documented_response_type"])==(req,resp),"exact types")
        require(row["request_schema_ref"]==ref_type(req,names[0]) and row["immediate_response_schema_ref"]==ref_type(resp,names[1]),"selected roots vs Common type-only")
        require(row["xsd_structure"]==dict(service_group_members=declared,service_global_elements=declared,common_types=[t for t in (req,resp) if t and not t.startswith(S+".")],get_request_default_anytype=False),"no invented group declaration")
        require(row["transport_method"]==("GET" if req is None else "POST") and row["transport_locators"]==transport and row["selection_parameters"]==selection,"exact transport/selection")
        require(row["response_context"]==dict(compositor="choice",operation_error_path="OperationErrorMessage/ErrorCode",mandatory_value_in_error_wrapper=True,operation_not_supported_enum_allowed=False,universal_unsupported_encoding_established=False,data_accepted_error_path="DataAcceptedResponseData/ErrorCode" if resp=="DataAcceptedResponseStructure" else None,documented_missing_availability_code=None,unsupported_representation_state="UNRESOLVED"),"exact response boundary, no PCS-001 expansion")
        cb=row["callback_context"]
        require(cb==(dict(change_notification_documented=True,payload_schema_ref=None,http_ack_requirement="UNRESOLVED",xml_ack_requirement="UNRESOLVED",heartbeat_member_in_immediate_response=False,delivery_interval="UNRESOLVED",evidence=[loc(DE,[32,33],"4.1.2.1.3 Subscribe"),loc(EN,[34],"6.1.2.1.3 Subscribe")]) if kind=="subscribe" else None),"callback scope and unknown ACK/cadence")
        require(row["normative_review"]==dict(independent_baseline="UNRESOLVED",group_application="conditional_shared_model_only" if family=="AllData" else "not_a_documented_subscription_triplet",client_invocation_duty_established=False,condition_false_or_unknown_fault_allowed=False),"no inferred baseline")
        ev=[inv,detail,hist,historical]+purpose+(convention if family=="AllData" else [loc(DE,[33],"4.1.2.1.5 Retrieve"),loc(EN,[34],"6.1.2.1.5 Retrieve")] if kind=="retrieve" else [])+[scope]
        require(row["obligation_evidence"]==ev,"exact original duty evidence")
        require(row["obligation"]=="UNRESOLVED" and row["inventory_optionality"]=="unmarked" and row["condition"] is None and row["review_state"]=="obligation_reviewed_unresolved" and row["unsupported_response"] is None and row["automatic_probe_allowed"] is False and row["probe_policy"]=="passive_only","no inferred duty or probe")
    require(p["service_presence"]==dict(obligation="UNRESOLVED",scope="distinct_functional_task_and_technical_address",minimum_instances=None,maximum_instances=None,multiple_instances_explicitly_permitted=True,evidence=purpose+[scope]),"instance scope")
    review=p["normative_scope_review"]
    require(review["provider_scope"]=="same_provider_instance_exact_service_profile_family_role" and review["independent_family_baseline"]==review["minimum_deployment"]==review["group_applicability"]=="UNRESOLVED" and review["selected_dependency_version"]=="1.0" and review["documentary_reference_target"]==COMMON and review["documentary_reference_explicit_edition"] is False and review["documented_family_model"]=="sdk_manifest/subscription_family_model_v0.1.json","separate scope and document authority")
    pub=review["discovery_publication"]
    require(pub==dict(protocol_label="_ibisip_http",txt_required=["ver"],txt_optional=["path"],srv_fields=["service_name","protocol","port","destination_host"],evidence=[loc(DE,[28],"3.5"),loc(DE,[19],"1.6"),loc(EN,[30],"5.5"),loc(EN,[21],"3.6")]),"exact discovery evidence")
    def check_locators(x):
        if isinstance(x,dict):
            if "source_id" in x and "printed_pages" in x:
                require(x["source_id"] in PINS and x["sha256"]==PINS[x["source_id"]],"exact original source locator")
            for value in x.values(): check_locators(value)
        elif isinstance(x,list):
            for value in x: check_locators(value)
    check_locators(p)
    usage=p["counting_usage_review"]
    require(usage["evidence"]==purpose[:2]+[loc(P,[12],"1.8"),loc(COMMON,[12],"1.20","Table 20"),loc(COMMON,[25],"2.6","Table 67")],"exact 2017-only usage/quality evidence")
    history=p["historical_packaging_review"]
    require(history["selected_service_blob"]==BLOBS[SX] and history["original_service_blob"]!=BLOBS[SX] and history["original_aggregate_pcs_globals"]==list(GLOBALS) and history["original_aggregate_pcs_group_members"]==list(GLOBALS) and history["original_service_globals"]==history["original_service_group_members"]==[] and history["whole_schema_equivalence_established"] is False and history["existing_finding"]=="PCS-002" and history["classification"]=="non_defect","historical packaging boundary")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=len(p["operations"]),obligations_terminal=0,obligations_unresolved=len(p["operations"]),automatic_probes_allowed=0,obligations_reviewed=len(p["operations"])),"derived counts")

def test_pcs10_negative_controls(data):
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({EX:"0"*40})),
        ("V2.1 profile alias",lambda p:p.update(profile_id="xsd:PassengerCountingService@2.1:official")),
        ("historical service chosen",lambda p:p.update(service_xsd_blob="600a3ee6290c630a4435fb06ca9803dabaceb788")),
        ("whole aggregate equivalence",lambda p:p["historical_packaging_review"].update(whole_schema_equivalence_established=True)),
        ("generic aggregate root imported",lambda p:p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest",declaration_scope="global_element")),
        ("invented group member",lambda p:p["operations"][1]["xsd_structure"]["service_group_members"].append(S+".SubscribeAllDataRequest")),
        ("invented Get request",lambda p:p["operations"][0]["xsd_structure"].update(get_request_default_anytype=True)),
        ("missing actual global",lambda p:p["operations"][0]["xsd_structure"]["service_global_elements"].clear()),
        ("missing operation",lambda p:p["operations"].pop()),
        ("V2.1 operation imported",lambda p:p["operations"][4].update(operation="StartCounting")),
        ("duplicate operation",lambda p:p["operations"][4].update(operation="GetAllData")),
        ("2014 table label used as XML",lambda p:p["operations"][0]["response_context"].update(operation_error_path="ErrorMessage/ErrorCode")),
        ("wrong historical page",lambda p:p["operations"][0]["historical_detail_locator"].update(printed_pages=[86])),
        ("wrong source pin",lambda p:p["operations"][0]["detail_locator"].update(sha256="0"*64)),
        ("later convention substituted",lambda p:p["operations"][1]["obligation_evidence"].pop()),
        ("unsupported code imported",lambda p:p["operations"][4]["response_context"].update(documented_missing_availability_code="OperationNotSupported")),
        ("unsupported matcher",lambda p:p["operations"][4].update(unsupported_response={"status":404})),
        ("mandatory duty inferred",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional duty inferred",lambda p:p["operations"][1].update(obligation="OPTIONAL")),
        ("legacy trigger",lambda p:p["operations"][1].update(condition={"fact":"confirmed_support","equals":True})),
        ("GET Retrieve",lambda p:p["operations"][3].update(transport_method="GET")),
        ("empty DoorID",lambda p:p["operations"][3].update(selection_parameters=[])),
        ("read-only Set",lambda p:p["operations"][4].update(invocation_effect="read_only")),
        ("auto probe",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("HTTP ACK invented",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("XML ACK invented",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("heartbeat imported",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("cross instance scope",lambda p:p["normative_scope_review"].update(provider_scope="all_vehicle_pcs")),
        ("single instance imposed",lambda p:p["service_presence"].update(maximum_instances=1)),
        ("automatic reset",lambda p:p["counting_usage_review"]["stop_based_method"].update(automatic_reset_allowed=True)),
        ("provider method exclusivity",lambda p:p["counting_usage_review"].update(provider_exclusive_support_inferred=True)),
        ("retroactive method transfer",lambda p:p["historical_packaging_review"]["historical_document_context"].update(retroactive_scope_transfer=True)),
    ]
    for name,mutate in controls:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_pcs10(trial)
        except (ValueError,ValidationError): print("OK  PCS V1.0 negative control rejected:",name)
        else: raise ValueError("PCS V1.0 negative control accepted: "+name)
    print("PASSED: PCS V1.0 5 documented operations / 4 group-local elements / 4 globals / 5 reviewed unresolved / 32 rejected controls / no probes")

if __name__=="__main__":
    data=load(PCS10)
    verify_pcs10(data)
    test_pcs10_negative_controls(data)
