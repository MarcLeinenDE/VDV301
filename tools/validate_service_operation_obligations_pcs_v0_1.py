#!/usr/bin/env python3
"""Independent PCS V2.1 inventory, selected schema context and obligation/safety gate."""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
PCS = "sdk_manifest/service_operation_obligations_pcs_v0.1.json"
PCS_SCHEMA = "sdk_manifest/service_operation_obligations_pcs_v0.1.schema.json"
PCS_VALIDATOR = "tools/validate_service_operation_obligations_pcs_v0_1.py"
SX, CX, EX = "IBIS-IP_PassengerCountingService_V2.1.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
SERVICE = "PassengerCountingService"
PID = "xsd:PassengerCountingService@2.1:official"
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
BLOBS = {"IBIS-IP_PassengerCountingService_V2.1.xsd":"59ef2ddb09b92db0d492974e38bad5b6be03865e","IBIS-IP_common_V1.0.xsd":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c","IBIS-IP_Enumerations_V1.0.xsd":"a9bea5bc73003ed91ded8519db06c32c4067831d"}
PPIN = "572f07adbb6999463433a3e764e47f29c8157a4e63aa88ea7c927393da7ec043"
BPIN = "685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a"
P, B = "PCS_V2.1", "VDV301-2_BASE_V2.1"
ROLE = "client_request_provider_immediate_response"
NAMES = ("GetAllData","SubscribeAllData","UnsubscribeAllData","RetrieveSpecificDoorData","SetCounterData","StartCounting","StopCounting","GetCountingState","SubscribeCountingState","UnsubscribeCountingState")
SPECS = (
    ("query","AllData",None,"PassengerCountingService.GetAllDataResponseStructure",[11],"1.3","Tables 2–3",[],"read_only"),
    ("subscribe","AllData","SubscribeRequestStructure","SubscribeResponseStructure",[11],"1.4",None,[],"subscription_create"),
    ("unsubscribe","AllData","UnsubscribeRequestStructure","UnsubscribeResponseStructure",[11],"1.5",None,[],"subscription_remove"),
    ("retrieve","SpecificDoorData","PassengerCountingService.RetrieveSpecificDoorDataRequestStructure","PassengerCountingService.RetrieveSpecificDoorDataResponseStructure",[12],"1.6","Tables 4–6",["DoorID"],"read_only"),
    ("counter_mutation","CounterData","PassengerCountingService.SetCounterDataRequestStructure","DataAcceptedResponseStructure",[12],"1.7","Table 7",["DoorSetList"],"counter_set_or_reset"),
    ("counting_control","CountingControl","PassengerCountingService.StartCountingRequestStructure","DataAcceptedResponseStructure",[16],"1.10","Tables 8–10",["DoorIdList"],"activate_counting"),
    ("counting_control","CountingControl","PassengerCountingService.StopCountingRequestStructure","DataAcceptedResponseStructure",[16],"1.11","Table 11",["DoorIdList"],"deactivate_counting"),
    ("query","CountingState",None,"PassengerCountingService.GetCountingStateResponseStructure",[16,17],"1.12","Tables 12–15",[],"read_only"),
    ("subscribe","CountingState","SubscribeRequestStructure","SubscribeResponseStructure",[17],"1.13",None,[],"subscription_create"),
    ("unsubscribe","CountingState","UnsubscribeRequestStructure","UnsubscribeResponseStructure",[17],"1.14",None,[],"subscription_remove"),
)
GLOBALS = {SERVICE+"."+n: SERVICE+"."+n+"Structure" for n in ("GetAllDataResponse","RetrieveSpecificDoorDataRequest","RetrieveSpecificDoorDataResponse","SetCounterDataRequest")}
ERRORS = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok: raise ValueError(message)

def blob(path):
    raw=(ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typename, compositor):
    node=root.find(f"xs:complexType[@name='{typename}']/xs:{compositor}",NS)
    require(node is not None, "missing type/compositor "+typename)
    return [(e.get("name"),e.get("type"),e.get("minOccurs","1"),e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]

def enum(root,name):
    return [e.get("value") for e in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]

def loc(source,pages,section,table=None):
    return dict(source_id=source,sha256=PPIN if source==P else BPIN,printed_pages=pages,section=section,table=table)

def ref_type(typ,name):
    return None if typ is None else dict(filename=SX if typ.startswith(SERVICE+".") else CX,
        root=name if name in GLOBALS else None,type=typ,declaration_scope="global_element" if name in GLOBALS else "group_local_type_only")

def verify_pcs(pcs):
    schema=load(PCS_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(pcs)
    p=pcs["profiles"][0]
    require(p["profile_id"]==PID and p["service"]==SERVICE and p["service_version"]=="2.1" and p["xsd_authority"]=="official" and p["service_xsd"]==SX and p["service_xsd_blob"]==BLOBS[SX] and p["dependency_closure"]==BLOBS,"exact PCS identity")
    require(p["document_source_ids"]==[P] and p["supplemental_source_ids"]==[B,"COMMON_V1.0","COMMON_V2.1"],"exact source scope")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    authority=load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]
    require(all(f in authority["official"] for f in BLOBS),"official mixed-version closure")
    roots={f:ET.parse(ROOT/f).getroot() for f in BLOBS}
    s,c,e=roots[SX],roots[CX],roots[EX]
    require({x.get("schemaLocation") for x in s.findall("xs:include",NS)}=={CX,EX},"exact PCS includes")
    require({x.get("schemaLocation") for x in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact transitive closure")
    require({x.get("name"):x.get("type") for x in s.findall("xs:element",NS)}==GLOBALS and not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"exact four globals; no Common globals")
    group=s.find("xs:group[@name='PassengerCountingServiceGroup']/xs:sequence",NS)
    require(group is not None,"exact group")
    pairs=[(x.get("name"),x.get("type")) for x in group.findall("xs:element",NS)]
    expected=[]
    require(enum(e,"ErrorCodeEnumeration")==ERRORS,"exact selected enum excludes OperationNotSupported")
    require(enum(e,"DoorCountingObjectClassEnumeration")==["Adult","Child","Bike","WheelChair","Pram","Unidentified","Other"],"exact object lexemes")
    require(enum(e,"DoorCountingQualityEnumeration")==["Defect","Regular","Sabotage","Other"],"exact quality lexemes")
    require(enum(s,"CountingStateEnumeration")==["StartRequested","Started","StopRequested","Stopped"],"exact counting states")
    require(members(c,"IBIS-IP.string","sequence")==[("Value","xs:string","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"exact error wrapper")
    for verb in ("Subscribe","Unsubscribe"):
        require(members(c,verb+"RequestStructure","sequence")==[("Client-IP-Address","IBIS-IP.string","1","1"),("ReplyPort","IBIS-IP.int","0","1"),("ReplyPath","IBIS-IP.string","0","1")],"exact shared request")
        require(members(c,verb+"ResponseStructure","choice")==[("Active","IBIS-IP.boolean","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"historical choice no Heartbeat")
    require(members(c,"DataAcceptedResponseStructure","choice")==[("DataAcceptedResponseData","DataAcceptedResponseDataStructure","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"DRCOM10-002 exact choice")
    require(members(c,"DataAcceptedResponseDataStructure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),("DataAccepted","IBIS-IP.boolean","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1"),("ErrorInformation","IBIS-IP.string","0","1")],"exact DataAccepted data")
    require(members(c,"DoorCountingStructure","sequence")==[("ObjectClass","DoorCountingObjectClassEnumeration","1","1"),("In","IBIS-IP.int","1","1"),("Out","IBIS-IP.int","1","1"),("CountQuality","DoorCountingQualityEnumeration","0","1")],"quality optional")
    require(members(c,"DoorCountingListStructure","sequence")==[("DoorID","IBIS-IP.NMTOKEN","1","1"),("CountSet","DoorCountingStructure","1","unbounded")],"exact count list")
    require(members(c,"DoorInformationStructure","sequence")==[("DoorID","IBIS-IP.NMTOKEN","1","1"),("Count","DoorCountingStructure","1","unbounded"),("State","DoorStateStructure","0","1")],"exact door info")
    require(members(s,SERVICE+".GetAllDataResponseStructure","choice")==[("AllData",SERVICE+".AllDataStructure","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"GetAllData choice")
    require(members(s,SERVICE+".AllDataStructure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),("CountingData","DoorInformationStructure","0","unbounded")],"zero or more counting data")
    require(members(s,SERVICE+".RetrieveSpecificDoorDataRequestStructure","sequence")==[("DoorID","IBIS-IP.NMTOKEN","1","1")],"exact one DoorID, annotation not authority")
    require(members(s,SERVICE+".RetrieveSpecificDoorDataResponseStructure","choice")==[("SpecificDoorData",SERVICE+".SpecificDoorDataStructure","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"Retrieve choice")
    require(members(s,SERVICE+".SpecificDoorDataStructure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),("CountingData","DoorInformationStructure","1","1")],"exact one specific count")
    require(members(s,SERVICE+".SetCounterDataRequestStructure","sequence")==[("DoorSetList","DoorCountingListStructure","1","unbounded")],"mutating count list")
    for verb in ("Start","Stop"):
        require(members(s,SERVICE+"."+verb+"CountingRequestStructure","sequence")==[("DoorIdList","DoorIdListType","1","1")],"exact control list")
    require(members(s,"DoorIdListType","sequence")==[("DoorID","DoorIdType","1","unbounded")],"nonempty door ID list")
    require(s.find("xs:complexType[@name='DoorIdType']/xs:complexContent/xs:extension",NS).get("base")=="IBIS-IP.NMTOKEN","exact DoorIdType base")
    require(members(s,SERVICE+".GetCountingStateResponseStructure","choice")==[("Data",SERVICE+".CountingStatesStructure","1","1"),("ErrorMessage","IBIS-IP.string","1","1")],"exact CountingState error branch")
    require(members(s,SERVICE+".CountingStatesStructure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),("CountingStates","CountingStateStructure","1","unbounded")],"exact count states list")
    require(members(s,"CountingStateStructure","sequence")==[("DoorID","DoorIdType","1","1"),("CountingState","CountingStateEnumeration","1","1")],"exact state member")
    pins={x["source_id"]:x["expected_sha256"] for x in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_loc(l):
        require(l["source_id"] in {P,B,"COMMON_V1.0","COMMON_V2.1"} and l["sha256"]==pins[l["source_id"]],"exact original source pin")
    inv=loc(P,[10],"1.2 Operations of the PassengerCountingService","Table 1")
    purpose=[loc(P,[8],"1.1 Aufgaben des Dienstes und die Nutzung"),loc(P,[9],"1.1 Tasks of the Service and its Usage")]
    scope=loc(B,[60,61],"5.1.2 Nur ein Dienst pro Fachlichkeit / One Service only per Functionality")
    convention=loc(B,[53],"4.1.3 Konvention zu Get/Subscribe/Unsubscribe / Conventions for Get/Subscribe/Unsubscribe")
    transport=loc(B,[41,42,43],"4.1.1 Verwendung von HTTP-POST und HTTP-GET / Use of HTTP-POST and HTTP-GET")
    require([o["operation"] for o in p["operations"]]==list(NAMES),"exact ten independently documented operations")
    for i,(name,spec,row) in enumerate(zip(NAMES,SPECS,p["operations"])):
        kind,family,req,resp,pages,sec,table,selection,effect=spec
        optional=i>=5
        names=[SERVICE+"."+name+"Request",SERVICE+"."+name+"Response"]
        expected.extend(zip(names,[req,resp]))
        isgroup=family in ("AllData","CountingState")
        detail=loc(P,pages,sec+" Data Structures of "+("Optional " if optional else "")+"Operation "+name,table)
        require((row["interaction_role"],row["operation_kind"],row["data_family"],row["invocation_effect"])==(ROLE,kind,family,effect),"exact role/family/effect "+name)
        require(row["inventory_locator"]==inv and row["detail_locator"]==detail and row["literal_inventory_name"]==name,"exact original body locators "+name)
        require(row["documented_request_type"]==req and row["documented_response_type"]==resp,"exact documented types")
        require(row["request_schema_ref"]==ref_type(req,names[0]) and row["immediate_response_schema_ref"]==ref_type(resp,names[1]),"actual global vs group local declaration")
        require(row["xsd_structure"]==dict(service_group_members=names,service_global_elements=[n for n in names if n in GLOBALS],common_types=[t for t in (req,resp) if t and not t.startswith(SERVICE+".")],get_request_default_anytype=req is None),"exact local/global context")
        require(row["transport_method"]==("GET" if req is None else "POST") and row["transport_locators"]==[transport],"exact transport")
        require(row["selection_parameters"]==selection,"exact selection parameters")
        require(row["response_context"]==dict(compositor="choice",operation_error_path=("ErrorMessage" if name=="GetCountingState" else "OperationErrorMessage")+"/ErrorCode",mandatory_value_in_error_wrapper=True,operation_not_supported_enum_allowed=False,universal_unsupported_encoding_established=False,data_accepted_error_path="DataAcceptedResponseData/ErrorCode" if resp=="DataAcceptedResponseStructure" else None,documented_missing_availability_code="OperationNotSupported" if optional else None,unsupported_representation_state="UNRESOLVED_PCS_001" if optional else "UNRESOLVED"),"exact response boundary, no unsupported encoding inferred")
        cb=row["callback_context"]
        if kind=="subscribe":
            require(cb==dict(change_notification_documented=True,payload_schema_ref=None,http_ack_requirement="UNRESOLVED",xml_ack_requirement="UNRESOLVED",heartbeat_member_in_immediate_response=False,delivery_interval="UNRESOLVED",evidence=[loc(B,[47],"4.1.2.1.3 Subscribe")]),"no callback ACK or cadence invention")
        else: require(cb is None,"callback only for registration")
        duty="OPTIONAL" if optional else "UNRESOLVED"
        require(row["inventory_optionality"]==("explicit_optional" if optional else "unmarked") and row["obligation"]==duty and row["condition"] is None and row["review_state"]==("obligation_verified" if optional else "obligation_reviewed_unresolved"),"exact individual duty")
        require(row["normative_review"]==dict(independent_baseline=duty,group_application="conditional_shared_model_only" if isgroup else "not_a_documented_subscription_triplet",client_invocation_duty_established=False,condition_false_or_unknown_fault_allowed=False),"no standalone group rule")
        require(row["unsupported_response"] is None and row["probe_policy"]=="passive_only" and row["automatic_probe_allowed"] is False,"no matcher or active probe")
        evidence=[inv,detail]+purpose+([convention] if isgroup else [loc(B,[48,49],"4.1.2.1.5 Retrieve")] if kind=="retrieve" else [])+[scope]
        require(row["obligation_evidence"]==evidence,"exact individual source evidence")
        for l in [inv,detail,transport]+evidence+(cb["evidence"] if cb else []):check_loc(l)
    require(pairs==expected and len(pairs)==20,"exact 20 group-local declarations")
    presence=p["service_presence"]
    require(presence==dict(obligation="UNRESOLVED",scope="distinct_functional_task_and_technical_address",minimum_instances=None,maximum_instances=None,multiple_instances_explicitly_permitted=True,evidence=purpose+[scope]),"no invented instance minimum or maximum")
    review=p["normative_scope_review"]
    require(review["provider_scope"]=="same_provider_instance_exact_service_profile_family_role" and review["independent_family_baseline"]==review["minimum_deployment"]==review["group_applicability"]=="UNRESOLVED","same instance, no baseline")
    require(review["documented_family_model"]=="sdk_manifest/subscription_family_model_v0.1.json" and review["selected_dependency_version"]=="1.0" and review["documentary_reference_target"]=="COMMON_V2.1" and review["documentary_reference_explicit_edition"] is False,"exact document vs XSD boundary")
    pub=review["discovery_publication"]
    require(pub["protocol_label"]=="_ibisip_http" and pub["txt_required"]==["ver"] and pub["txt_optional"]==["path"] and pub["srv_fields"]==["service_name","protocol","port","destination_host"],"exact discovery")
    require([l["printed_pages"] for l in pub["evidence"]]==[[38,39],[20]],"exact discovery locators")
    usage=p["counting_usage_review"]
    require(usage["client_methods_mutually_exclusive"] is True and usage["provider_exclusive_support_inferred"] is False and usage["automatic_counting_control_allowed"] is False,"client method exclusivity not provider support")
    require(usage["continuous_method"]==dict(operations=["GetAllData","SubscribeAllData","UnsubscribeAllData"],automatic_reset_allowed=False,counter_overflow_possible=True),"continuous method")
    require(usage["stop_based_method"]==dict(operations=["RetrieveSpecificDoorData","SetCounterData"],single_consumer_only=True,reset_after_successful_receive=True,departure_context_required=True,automatic_reset_allowed=False),"reset safety")
    require(usage["absent_count_quality_xsd_invalid"] is False and usage["count_quality_missing_semantics"]=="UNRESOLVED" and usage["valid_count_quality"]==["Regular"] and usage["invalid_count_quality"]==["Defect","Sabotage","Other"],"separate quality from XSD validity")
    require(usage["evidence"]==purpose+[loc(P,[13],"1.8 Nutzung des Datenfeldes “DoorCounting.CountQuality”"),loc(P,[16],"1.10 Data Structures of Optional Operation StartCounting","Tables 8–10"),loc(P,[16],"1.11 Data Structures of Optional Operation StopCounting","Table 11")],"exact safety and quality locators")
    for l in presence["evidence"]+review["evidence"]+pub["evidence"]+usage["evidence"]:check_loc(l)
    rows=p["operations"]
    require(pcs["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=len(rows),obligations_terminal=sum(x["obligation"]!="UNRESOLVED" for x in rows),obligations_unresolved=sum(x["obligation"]=="UNRESOLVED" for x in rows),automatic_probes_allowed=sum(x["automatic_probe_allowed"] for x in rows),obligations_reviewed=sum(x["review_state"] in ("obligation_verified","obligation_reviewed_unresolved") for x in rows)),"derived PCS counts")

def test_pcs_negative_controls(pcs):
    controls=[
        ("dependency substitution",lambda p:p["dependency_closure"].update({EX:"0"*40})),
        ("invented global subscribe root",lambda p:p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest",declaration_scope="global_element")),
        ("actual Get global erased",lambda p:p["operations"][0]["immediate_response_schema_ref"].update(root=None,declaration_scope="group_local_type_only")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][8].update(operation="SubscribeAllData")),
        ("wrong CountingState error",lambda p:p["operations"][7]["response_context"].update(operation_error_path="OperationErrorMessage/ErrorCode")),
        ("wrong DataAccepted error",lambda p:p["operations"][5]["response_context"].update(data_accepted_error_path=None)),
        ("newer enum imported",lambda p:p["operations"][5]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("fabricated unsupported matcher",lambda p:p["operations"][5].update(unsupported_response={"status":404})),
        ("unsupported encoding invented",lambda p:p["operations"][5]["response_context"].update(universal_unsupported_encoding_established=True)),
        ("optional duty promoted",lambda p:p["operations"][5].update(obligation="MANDATORY")),
        ("unmarked made optional",lambda p:p["operations"][0].update(inventory_optionality="explicit_optional",obligation="OPTIONAL",review_state="obligation_verified")),
        ("optional marker erased",lambda p:p["operations"][7].update(inventory_optionality="unmarked",obligation="UNRESOLVED",review_state="obligation_reviewed_unresolved")),
        ("legacy trigger invented",lambda p:p["operations"][8].update(condition={"fact":"confirmed_support","equals":True})),
        ("HTTP ACK inferred",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("XML ACK inferred",lambda p:p["operations"][8]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("heartbeat imported",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("callback root invented",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"root":"PassengerCountingService.GetAllDataResponse"})),
        ("retrieve GET instead of POST",lambda p:p["operations"][3].update(transport_method="GET")),
        ("retrieve empty door selection",lambda p:p["operations"][3].update(selection_parameters=[])),
        ("set declared read only",lambda p:p["operations"][4].update(invocation_effect="read_only")),
        ("start automatic probe",lambda p:p["operations"][5].update(automatic_probe_allowed=True)),
        ("mixed client methods",lambda p:p["counting_usage_review"].update(client_methods_mutually_exclusive=False)),
        ("provider exclusive method inferred",lambda p:p["counting_usage_review"].update(provider_exclusive_support_inferred=True)),
        ("unsafe reset",lambda p:p["counting_usage_review"]["stop_based_method"].update(automatic_reset_allowed=True)),
        ("multiple resetting consumers",lambda p:p["counting_usage_review"]["stop_based_method"].update(single_consumer_only=False)),
        ("missing quality invalid XML",lambda p:p["counting_usage_review"].update(absent_count_quality_xsd_invalid=True)),
        ("cross-instance scope",lambda p:p["normative_scope_review"].update(provider_scope="all_vehicle_pcs")),
        ("single instance imposed",lambda p:p["service_presence"].update(maximum_instances=1)),
        ("wrong source pin",lambda p:p["operations"][0]["detail_locator"].update(sha256="0"*64)),
    ]
    for name,mutate in controls:
        trial=copy.deepcopy(pcs)
        mutate(trial["profiles"][0])
        try: verify_pcs(trial)
        except (ValueError,ValidationError): print("OK  PCS negative control rejected:",name)
        else: raise ValueError("PCS negative control accepted: "+name)
    print("PASSED: PCS 10 exact documented operations / 20 group-local elements / 4 globals / 5 optional / 5 reviewed unresolved / 30 rejected controls / no probes")

if __name__=="__main__":
    data=load(PCS)
    verify_pcs(data)
    test_pcs_negative_controls(data)
