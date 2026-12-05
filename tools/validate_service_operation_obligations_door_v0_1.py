#!/usr/bin/env python3
"""Independent Door V2.1 inventory, selected schema context and conservative duty audit.

No global adapter, network action, provider support inference or runtime matcher.
"""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
DOOR = "sdk_manifest/service_operation_obligations_door_v0.1.json"
DOOR_SCHEMA = "sdk_manifest/service_operation_obligations_door_v0.1.schema.json"
DOOR_VALIDATOR = "tools/validate_service_operation_obligations_door_v0_1.py"
SX, CX, EX = "IBIS-IP_DoorStateService_V2.1.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
BLOBS = {"IBIS-IP_DoorStateService_V2.1.xsd":"abff0f3960e2ec7a9caaa9ddeb6efff8f4183805","IBIS-IP_common_V1.0.xsd":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c","IBIS-IP_Enumerations_V1.0.xsd":"a9bea5bc73003ed91ded8519db06c32c4067831d"}
NAMES = ("GetDoorOpenStates", "SubscribeDoorOpenStates", "UnsubscribeDoorOpenStates",
         "GetDoorOperationStates", "SubscribeDoorOperationStates", "UnsubscribeDoorOperationStates",
         "RetrieveSpecificDoorOpenState", "RetrieveSpecificDoorOperationState")
DPIN = "7413c99f2910f125947213561658ae9c808952d5b57700d155b939c899de26e8"
BPIN = "685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a"
ALLOWED = {"DOOR_V2.1", "VDV301-2_BASE_V2.1", "COMMON_V1.0", "COMMON_V2.1"}
ROLE = "client_request_provider_immediate_response"
ERRORS = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]
FAMILIES = ("DoorOpenStates","DoorOperationStates")
DETAILS = (([9,10],"2.1","Tables 2–4"),([10],"2.2",None),([10],"2.3",None),
           ([10,11],"2.4","Tables 5–7"),([11],"2.5",None),([11],"2.6",None),
           ([11,12],"2.7","Tables 8–9"),([12],"2.8","Tables 10–11"))

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def blob(path):
    raw = (ROOT / path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typename, compositor):
    node = root.find(f"xs:complexType[@name='{typename}']/xs:{compositor}", NS)
    require(node is not None, "missing exact type/compositor "+typename)
    return [(e.get("name"),e.get("type"),e.get("minOccurs","1"),e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]

def enum(root, name):
    return [e.get("value") for e in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]

def ref_type(typename):
    return None if typename is None else dict(filename=SX if typename.startswith("DoorStateService.") else CX,
        root=None,type=typename,declaration_scope="group_local_type_only")

def verify_door(door):
    schema = load(DOOR_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(door)
    p = door["profiles"][0]
    require(p["service"]=="DoorStateService" and p["service_version"]=="2.1" and p["service_xsd"]==SX and p["service_xsd_blob"]==BLOBS[SX],"exact Door identity")
    require(p["document_source_ids"]==["DOOR_V2.1"] and p["supplemental_source_ids"]==["VDV301-2_BASE_V2.1","COMMON_V1.0","COMMON_V2.1"],"exact source scope")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    authority=load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]
    require(all(f in authority["official"] for f in BLOBS),"official mixed-version closure")
    roots={f:ET.parse(ROOT/f).getroot() for f in BLOBS}
    require({e.get("schemaLocation") for e in roots[SX].findall("xs:include",NS)}=={CX,EX},"exact Door includes")
    require({e.get("schemaLocation") for e in roots[CX].findall("xs:include",NS)}=={EX} and not roots[EX].findall("xs:include",NS),"exact transitive closure")
    require(all(not rt.findall("xs:element",NS) for rt in roots.values()),"no actual global root in selected closure")
    group=roots[SX].find("xs:group[@name='DoorStateServiceGroup']/xs:sequence",NS)
    require(group is not None,"exact group")
    pairs=[(e.get("name"),e.get("type")) for e in group.findall("xs:element",NS)]
    require(len(pairs)==16,"16 local declarations")
    expected=[]
    require(enum(roots[EX],"ErrorCodeEnumeration")==ERRORS,"exact seven codes")
    require(enum(roots[EX],"DoorOpenStateEnumeration")==["DoorsOpen","AllDoorsClosed","SingleDoorOpen","SingleDoorClosed"],"exact open states")
    require(enum(roots[EX],"DoorOperationStateEnumeration")==["Locked","Normal","EmergencyRelease"],"exact operation states")
    require(members(roots[CX],"IBIS-IP.string","sequence")==[("Value","xs:string","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"exact error wrapper")
    for verb in ("Subscribe","Unsubscribe"):
        require(members(roots[CX],verb+"RequestStructure","sequence")==[("Client-IP-Address","IBIS-IP.string","1","1"),("ReplyPort","IBIS-IP.int","0","1"),("ReplyPath","IBIS-IP.string","0","1")],"historical request fields")
        require(members(roots[CX],verb+"ResponseStructure","choice")==[("Active","IBIS-IP.boolean","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"historical choice no heartbeat")
    pins={x["source_id"]:x["expected_sha256"] for x in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_loc(l):
        require(l["source_id"] in ALLOWED and l["sha256"]==pins[l["source_id"]],"exact registered original source")
    def inventory(l):
        return l==dict(source_id="DOOR_V2.1",sha256=DPIN,printed_pages=[9],section="2 Operations of the DoorStateService",table="Table 1")
    require([o["operation"] for o in p["operations"]]==list(NAMES),"eight independently documented operations")
    for i,row in enumerate(p["operations"]):
        name=NAMES[i]
        verb=next(v for v in ("Get","Subscribe","Unsubscribe","Retrieve") if name.startswith(v))
        family=name[len(verb):]
        if verb=="Get": req=None
        elif verb=="Retrieve": req="DoorStateService."+name+"RequestStructure"
        else: req=verb+"RequestStructure"
        resp="DoorStateService."+name+"ResponseStructure" if verb in ("Get","Retrieve") else verb+"ResponseStructure"
        names=["DoorStateService."+name+"Request","DoorStateService."+name+"Response"]
        expected.extend(zip(names,[req,resp]))
        require(row["interaction_role"]==ROLE and row["data_family"]==family and row["operation_kind"]==("query" if verb=="Get" else verb.lower()),"role and family "+name)
        require(row["documented_request_type"]==req and row["documented_response_type"]==resp,"exact documented types "+name)
        require(row["request_schema_ref"]==ref_type(req) and row["immediate_response_schema_ref"]==ref_type(resp),"type-only context without synthetic roots "+name)
        require(row["xsd_structure"]==dict(service_group_members=names,service_global_elements=[],common_types=[req,resp] if verb in ("Subscribe","Unsubscribe") else [],get_request_default_anytype=verb=="Get"),"exact local context")
        require(row["transport_method"]==("GET" if verb=="Get" else "POST"),"exact method")
        require(row["literal_inventory_name"]== (name.replace("Operation","Open") if i in (4,5) else name),"literal DRS-001 copied rows preserved")
        detail=row["detail_locator"]
        pages,sec,table=DETAILS[i]
        require(detail==dict(source_id="DOOR_V2.1",sha256=DPIN,printed_pages=pages,section=sec+" Data Structures of Operation "+name,table=table),"exact detail body")
        require(row["inventory_locator"]==detail if i in (4,5) else inventory(row["inventory_locator"]),"corrected actual inventory evidence")
        require(row["transport_locators"]==[dict(source_id="VDV301-2_BASE_V2.1",sha256=BPIN,printed_pages=[41,42,43],section="4.1.1 Verwendung von HTTP-POST und HTTP-GET / Use of HTTP-POST and HTTP-GET",table=None)],"exact transport evidence")
        error="ErrorMessage" if verb=="Retrieve" else "OperationErrorMessage"
        require(row["response_context"]==dict(compositor="choice",operation_error_path=error+"/ErrorCode",mandatory_value_in_error_wrapper=True,operation_not_supported_enum_allowed=False,universal_unsupported_encoding_established=False),"exact response/error boundary")
        if verb=="Get":
            d=name+"ResponseData"
            require(members(roots[SX],resp,"choice")==[(d,"DoorStateService."+d+"Structure","1","1"),(error,"IBIS-IP.string","1","1")],"Get choice")
            specific="SpecificDoorOpenState" if family=="DoorOpenStates" else "SpecificDoorOperationState"
            require(members(roots[SX],"DoorStateService."+d+"Structure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),(family,"DoorStateService."+specific+"Structure","1","unbounded")],"Get list")
        if verb=="Retrieve":
            require(members(roots[SX],req,"choice")==[("DoorID","IBIS-IP.NMTOKEN","1","1")],"required DoorID")
            child="DoorOpenState" if name.endswith("OpenState") else "DoorOperationState"
            require(members(roots[SX],resp,"choice")==[(child,"DoorStateService.Specific"+child+"Structure","1","1"),(error,"IBIS-IP.string","1","1")],"Retrieve exact ErrorMessage not PDF branch")
        require(row["selection_parameters"]==(["DoorID"] if verb=="Retrieve" else []),"selection boundary")
        cb=row["callback_context"]
        if verb=="Subscribe":
            require(cb==dict(change_notification_documented=True,payload_schema_ref=None,http_ack_requirement="UNRESOLVED",xml_ack_requirement="UNRESOLVED",heartbeat_member_in_immediate_response=False,delivery_interval="UNRESOLVED",evidence=[dict(source_id="VDV301-2_BASE_V2.1",sha256=BPIN,printed_pages=[47],section="4.1.2.1.3 Subscribe",table=None)]),"no invented callback or cadence")
        else: require(cb is None,"only subscribe callback context")
        require(row["obligation"]=="UNRESOLVED" and row["condition"] is None and row["review_state"]=="obligation_reviewed_unresolved","no standalone duty inference")
        require(row["normative_review"]==dict(independent_baseline="UNRESOLVED",group_application="not_a_documented_subscription_triplet" if verb=="Retrieve" else "conditional_shared_model_only",client_invocation_duty_established=False,condition_false_or_unknown_fault_allowed=False),"duty/role boundary")
        require(row["unsupported_response"] is None and row["probe_policy"]=="passive_only" and row["automatic_probe_allowed"] is False,"no unsupported matcher or probe")
        for l in [row["inventory_locator"],detail]+row["transport_locators"]+row["obligation_evidence"]+(cb["evidence"] if cb else []): check_loc(l)
        require(len(row["obligation_evidence"])==6 and inventory(row["obligation_evidence"][0]) and row["obligation_evidence"][1]==detail,"complete duty evidence")
        require([l["printed_pages"] for l in row["obligation_evidence"][2:]]==[[7],[8],[48,49] if verb=="Retrieve" else [53],[60,61]],"exact duty pages")
    require(pairs==expected,"exact 16 group-local operation declarations; untyped Get stays untyped")
    for suffix in ("OpenState","OperationState"):
        require(members(roots[SX],"DoorStateService.SpecificDoor"+suffix+"Structure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),("DoorID","IBIS-IP.NMTOKEN","1","1"),(suffix,"Door"+suffix+"Structure","1","1")],"specific door structure")
        require(members(roots[CX],"Door"+suffix+"Structure","sequence")==[("Value","Door"+suffix+"Enumeration","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"exact common door type")
    presence=p["service_presence"]
    require(presence["obligation"]=="UNRESOLVED" and presence["scope"]=="distinct_functional_task_and_technical_address" and presence["minimum_instances"] is None and presence["maximum_instances"] is None and presence["multiple_instances_explicitly_permitted"] is True,"no invented instance minimum or maximum")
    require([l["printed_pages"] for l in presence["evidence"]]==[[7],[8],[60,61]],"instance source body")
    scope=p["normative_scope_review"]
    require(scope["provider_scope"]=="same_provider_instance_exact_service_profile_family_role" and scope["independent_family_baseline"]==scope["minimum_deployment"]==scope["group_applicability"]=="UNRESOLVED","same instance scope, no minimum inference")
    require(scope["documented_family_model"]=="sdk_manifest/subscription_family_model_v0.1.json" and scope["selected_dependency_version"]=="1.0" and scope["documentary_reference_target"]=="COMMON_V2.1" and scope["documentary_reference_explicit_edition"] is False,"document/selected version boundary")
    pub=scope["discovery_publication"]
    require(pub["protocol_label"]=="_ibisip_http" and pub["txt_required"]==["ver"] and pub["txt_optional"]==["path"] and pub["srv_fields"]==["service_name","protocol","port","destination_host"],"exact publication fields")
    require([l["printed_pages"] for l in pub["evidence"]]==[[38,39],[20]],"publication/version locators")
    for l in presence["evidence"]+scope["evidence"]+pub["evidence"]: check_loc(l)
    require(door["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=len(p["operations"]),obligations_terminal=0,obligations_unresolved=8,automatic_probes_allowed=0,obligations_reviewed=8),"derived Door counts")

def test_door_negative_controls(door):
    controls=[
        ("dependency substitution",lambda p:p["dependency_closure"].update({CX:"0"*40})),
        ("global root invented",lambda p:p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest")),
        ("copied operation name",lambda p:p["operations"][4].update(operation="SubscribeDoorOpenStates")),
        ("literal copied evidence erased",lambda p:p["operations"][4].update(literal_inventory_name="SubscribeDoorOperationStates")),
        ("wrong inventory locator",lambda p:p["operations"][4].update(inventory_locator=p["operations"][1]["inventory_locator"])),
        ("missing operation",lambda p:p["operations"].pop()),
        ("untyped Get tightened",lambda p:p["operations"][0]["xsd_structure"].update(get_request_default_anytype=False)),
        ("wrong Retrieve error branch",lambda p:p["operations"][6]["response_context"].update(operation_error_path="OperationErrorMessage/ErrorCode")),
        ("newer enum imported",lambda p:p["operations"][1]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("heartbeat imported",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("inferred callback XML ACK",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("inferred callback HTTP ACK",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("fabricated callback root",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"root":"DoorStateService.GetDoorOpenStatesResponse"})),
        ("wrong method",lambda p:p["operations"][6].update(transport_method="GET")),
        ("unconditional duty",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("standalone peer trigger",lambda p:p["operations"][1].update(condition={"fact":"confirmed_support","equals":True})),
        ("invented single instance",lambda p:p["service_presence"].update(maximum_instances=1)),
        ("cross-instance scope",lambda p:p["normative_scope_review"].update(provider_scope="all_vehicle_door_services")),
        ("edition inferred",lambda p:p["normative_scope_review"].update(documentary_reference_explicit_edition=True)),
        ("wrong discovery version",lambda p:p["normative_scope_review"]["discovery_publication"].update(txt_required=[])),
        ("automatic probe",lambda p:p["operations"][1].update(automatic_probe_allowed=True)),
        ("wrong original pin",lambda p:p["operations"][0]["detail_locator"].update(sha256="0"*64)),
    ]
    for name,mutate in controls:
        trial=copy.deepcopy(door); mutate(trial["profiles"][0])
        try: verify_door(trial)
        except (ValueError,ValidationError): print("OK  Door negative control rejected:",name)
        else: raise ValueError("Door negative control accepted: "+name)
    print("PASSED: Door 8 exact documented operations / 16 group-local elements / no globals / 8 reviewed unresolved / 22 rejected controls / no probes")

if __name__=="__main__":
    data=load(DOOR)
    verify_door(data)
    test_door_negative_controls(data)
