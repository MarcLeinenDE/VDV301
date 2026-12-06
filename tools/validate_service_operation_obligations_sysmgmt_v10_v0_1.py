#!/usr/bin/env python3
"""Independent historical SystemManagement V1.0 audit; no device actions."""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
SYSMGMT = "sdk_manifest/service_operation_obligations_sysmgmt_v10_v0.1.json"
SYSMGMT_SCHEMA = "sdk_manifest/service_operation_obligations_sysmgmt_v10_v0.1.schema.json"
SYSMGMT_VALIDATOR = "tools/validate_service_operation_obligations_sysmgmt_v10_v0_1.py"
S = "SystemManagementService"
PID = "xsd:SystemManagementService@1.0:official"
SX, CX, EX = "IBIS-IP_SystemManagementService_V1.0.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
BLOBS = {SX:"2d32630a0f1981e980e6a466e3f6a69136410f24", CX:"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c", EX:"a9bea5bc73003ed91ded8519db06c32c4067831d"}
FAMILIES = ("DeviceStatus", "ServiceStatus")
VERBS = ("Get","Subscribe","Unsubscribe")
ROLE = "client_request_provider_immediate_response"
GLOBAL = {S+".Get"+f+"Response": S+".Get"+f+"ResponseStructure" for f in FAMILIES}
DE, EN, B20, B21, COMMON = "VDV301-2_V1.0_DE", "VDV301-2_V1.0_EN", "VDV301-2_BASE_V2.0", "VDV301-2_BASE_V2.1", "COMMON_V1.0"
DETAIL_PAGES = [([67,68],[90],[103,104],[116,117]),([68],[90],[104],[117]),([68],[91],[104],[117]),([68,69],[91],[104],[117]),([69],[91],[104],[117]),([69],[91],[104],[117])]

def require(ok, message):
    if not ok:
        raise ValueError(message)

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def blob(path):
    raw = (ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typ, compositor):
    node = root.find(f"xs:complexType[@name='{typ}']/xs:{compositor}", NS)
    require(node is not None, "missing type/compositor "+typ)
    return [(e.get("name"),e.get("type"),e.get("minOccurs","1"),e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]

def enum(root, name):
    return [e.get("value") for e in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]

def verify_sysmgmt(data):
    schema = load(SYSMGMT_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p = data["profiles"][0]
    require((p["profile_id"],p["service"],p["service_version"],p["xsd_authority"],p["service_xsd"],p["service_xsd_blob"],p["dependency_closure"])==(PID,S,"1.0","official",SX,BLOBS[SX],BLOBS), "exact historical profile")
    require(all(blob(f)==h for f,h in BLOBS.items()),"selected blob pins")
    auth=load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]
    require(all(f in auth["official"] for f in BLOBS),"official route")
    s,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({x.get("schemaLocation") for x in s.findall("xs:include",NS)}=={CX,EX} and {x.get("schemaLocation") for x in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact closure")
    require({x.get("name"):x.get("type") for x in s.findall("xs:element",NS)}==GLOBAL and not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"two exact globals, no generic roots")
    group=s.find("xs:group[@name='SystemManagementServiceGroup']/xs:sequence",NS)
    require(group is not None and [(x.get("name"),x.get("type")) for x in group.findall("xs:element",NS)]==list(GLOBAL.items()),"two exact local declarations")
    require({x.get("name") for x in s.findall("xs:complexType",NS)}==set(GLOBAL.values())|{S+".Get"+f+"ResponseDataStructure" for f in FAMILIES},"exact four types")
    require(members(c,"IBIS-IP.string","sequence")==[("Value","xs:string","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"exact error wrapper")
    require(enum(e,"ErrorCodeEnumeration")==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"no OperationNotSupported")
    require(enum(e,"DeviceStateEnumeration")==["defective","notavailable","running"],"exact selected device states")
    require(enum(e,"ServiceStateEnumeration")==["defective","notrunning","running","standby"],"starting not selected")
    require(enum(e,"ServiceNameEnumeration")==["CustomerInformationService","DeviceManagementService","JourneyInformationService","BeaconLocationService","DistanceLocationService","GNSSLocationService","NetworkLocationService","SystemDocumentationService","SystemManagementService","TicketingService","TimeService","TestService"],"exact historical names, no successor alias")
    for verb in ("Subscribe","Unsubscribe"):
        require(members(c,verb+"RequestStructure","sequence")==[("Client-IP-Address","IBIS-IP.string","1","1"),("ReplyPort","IBIS-IP.int","0","1"),("ReplyPath","IBIS-IP.string","0","1")],"exact generic request")
        require(members(c,verb+"ResponseStructure","choice")==[("Active","IBIS-IP.boolean","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"exact exclusive response, no Heartbeat")
    require(members(c,"DeviceSpecificationStructure","sequence")==[("DeviceClass","DeviceClassEnumeration","1","1"),("DeviceID","IBIS-IP.NMTOKEN","1","1")],"device identity")
    require(members(c,"ServiceSpecificationStructure","sequence")==[("ServiceName","ServiceNameEnumeration","1","1"),("IBIS-IP-Version","IBIS-IP.NMTOKEN","1","1")],"device-local service identity")
    require(members(c,"ServiceIdentificationStructure","sequence")==[("Service","ServiceSpecificationStructure","1","1"),("Device","DeviceSpecificationStructure","1","1")],"system-level service identity")
    for family, item, state, identity in (("DeviceStatus","DeviceSpecificationWithState","DeviceState","DeviceSpecification"),("ServiceStatus","ServiceIdentificationWithState","ServiceState","ServiceIdentification")):
        root=S+".Get"+family+"Response"
        dat=root+"Data"
        require(members(s,root+"Structure","choice")==[(dat,dat+"Structure","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")],"exact qualified data choice")
        require(members(s,dat+"Structure","sequence")==[("TimeStamp","IBIS-IP.dateTime","1","1"),(item+"List",item+"ListStructure","1","1")],"required aggregate")
        require(members(c,item+"ListStructure","sequence")==[(item,item+"Structure","0","unbounded")],"selected zero-or-more cardinality")
        require(members(c,item+"Structure","sequence")==[(identity,identity+"Structure","1","1"),(state,state+"Enumeration","1","1")],"required identity/state")
    pins={x["source_id"]:x["expected_sha256"] for x in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    require(p["document_source_ids"]==[DE,EN,B20,B21] and p["supplemental_source_ids"]==[COMMON],"four independent publication contexts")
    allowed={DE,EN,B20,B21,COMMON}
    def check_locs(x):
        if isinstance(x,dict):
            if "printed_pages" in x:
                require(x["source_id"] in allowed and pins[x["source_id"]]==x["sha256"],"exact registered original pin")
            for v in x.values(): check_locs(v)
        elif isinstance(x,list):
            for v in x: check_locs(v)
    check_locs(p)
    presence=p["service_presence"]
    require(presence["obligation"]=="MANDATORY" and presence["minimum_instances"]==presence["maximum_instances"]==1 and presence["scope"]=="historical_2014_2016_ibis_ip_system_after_completed_automatic_base_service_startup" and presence["actual_publication_and_architecture_required"] is True and presence["unknown_context_manufacturer_fault_allowed"] is False,"historical presence scoped to completed startup")
    require([(x["source_id"],x["static_assignment_minimum"],x["central_start_minimum"],x["maximum_instances"]) for x in presence["later_publication_exceptions"]]==[(B20,0,1,1),(B21,0,1,1)],"no retrojection of later exception")
    require(p["normative_scope_review"]["group_applicability"]=="UNRESOLVED" and p["normative_scope_review"]["independent_family_baseline"]=="UNRESOLVED","independent applicability")
    require(p["historical_packaging_review"]["original_service_blob"]=="85390f99d6c19c88923ed9a5fc8a5706137708af" and p["historical_packaging_review"]["original_aggregate_blob"]=="41289eaed2674a169fdf77a10a2eff293c76d5c4" and p["historical_packaging_review"]["original_aggregate_service_globals"]==list(GLOBAL) and p["historical_packaging_review"]["whole_schema_equivalence_established"] is False,"historical provenance, not selected roots")
    require([o["operation"] for o in p["operations"]]==[v+f for f in FAMILIES for v in VERBS],"exact six historical operations")
    for row,pages in zip(p["operations"],DETAIL_PAGES):
        n=row["operation"]
        verb=next(v for v in VERBS if n.startswith(v))
        f=n[len(verb):]
        get=verb=="Get"
        sub=verb=="Subscribe"
        root=S+"."+n+"Response" if get else None
        req=None if get else verb+"RequestStructure"
        resp=root+"Structure" if get else verb+"ResponseStructure"
        ref=lambda typ,rt: None if typ is None else dict(filename=SX if rt else CX,root=rt,type=typ,declaration_scope="global_element" if rt else "common_type_only")
        require((row["data_family"],row["interaction_role"],row["operation_kind"],row["invocation_effect"])==(f,ROLE,"query" if get else "subscribe" if sub else "unsubscribe","read_only" if get else "subscription_create" if sub else "subscription_remove"),"exact role/family/effect")
        require(row["literal_inventory_name"]==n,"literal inventory identity")
        invs=[row["inventory_locator"],row["historical_inventory_locator"]]+row["comparison_inventory_locators"]
        require([(l["source_id"],l["printed_pages"],l["table"]) for l in invs]==[(DE,[67],"Tabelle 31"),(EN,[89,90],"Table 110"),(B20,[103],"Tabelle 36"),(B21,[116],"Tabelle 61")],"exact four actual inventory tables")
        details=[row["detail_locator"],row["historical_detail_locator"]]+row["comparison_detail_locators"]
        require([(l["source_id"],l["printed_pages"]) for l in details]==list(zip((DE,EN,B20,B21),pages)),"exact original detail pages")
        if n=="UnsubscribeServiceStatus":
            require(details[0]["section"]=="Datenstrukturen der Operation UnsubscribeSystemStatus","unnumbered DE body, not inferred number")
        require((row["documented_request_type"],row["documented_response_type"])==(req,resp) and row["request_schema_ref"]==ref(req,None) and row["immediate_response_schema_ref"]==ref(resp,root),"exact selected roots and type-only refs")
        require(row["xsd_structure"]==dict(service_group_members=[root] if get else [],service_global_elements=[root] if get else [],common_types=[] if get else [req,resp],get_request_default_anytype=False),"no aggregate root import")
        require(row["transport_method"]==("GET" if get else "POST") and row["selection_parameters"]==[],"bodyless Get/parameterized subscription")
        require(row["response_context"]==dict(compositor="choice",operation_error_path="OperationErrorMessage/ErrorCode",mandatory_value_in_error_wrapper=True,operation_not_supported_enum_allowed=False,universal_unsupported_encoding_established=False,data_accepted_error_path=None,documented_missing_availability_code=None,unsupported_representation_state="UNRESOLVED"),"exact error semantics")
        cb=row["callback_context"]
        require((cb is not None)==sub,"callback only on registration")
        if cb:
            require(cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED" and cb["heartbeat_member_in_immediate_response"] is False and cb["change_notification_documented"] is True,"no inferred callback/ACK/heartbeat")
        require(row["obligation"]=="UNRESOLVED" and row["condition"] is None and row["review_state"]=="obligation_reviewed_unresolved" and row["unsupported_response"] is None and row["automatic_probe_allowed"] is False and row["probe_policy"]==("passive_only" if get else "explicit_opt_in_required"),"no invented individual duty or probe")
        require(row["normative_review"]==dict(independent_baseline="UNRESOLVED",group_application="conditional_shared_model_only",client_invocation_duty_established=False,condition_false_or_unknown_fault_allowed=False),"no independent baseline")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=len(p["operations"]),obligations_terminal=0,obligations_unresolved=len(p["operations"]),automatic_probes_allowed=0,obligations_reviewed=len(p["operations"])),"derived counts")

def test_sysmgmt_negative_controls(data):
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({EX:"0"*40})),
        ("successor alias",lambda p:p.update(profile_id="xsd:SystemMonitoringService@2.2:official")),
        ("original service chosen",lambda p:p.update(service_xsd_blob="85390f99d6c19c88923ed9a5fc8a5706137708af")),
        ("aggregate equivalence",lambda p:p["historical_packaging_review"].update(whole_schema_equivalence_established=True)),
        ("generic root imported",lambda p:p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest",declaration_scope="global_element")),
        ("invented group member",lambda p:p["operations"][1]["xsd_structure"]["service_group_members"].append("SubscribeRequest")),
        ("invented Get request",lambda p:p["operations"][0]["xsd_structure"].update(get_request_default_anytype=True)),
        ("missing response global",lambda p:p["operations"][0]["xsd_structure"]["service_global_elements"].clear()),
        ("missing operation",lambda p:p["operations"].pop()),
        ("SystemStatus alias",lambda p:p["operations"][3].update(operation="GetSystemStatus")),
        ("duplicate operation",lambda p:p["operations"][3].update(operation="GetDeviceStatus")),
        ("inferred DE heading number",lambda p:p["operations"][5]["detail_locator"].update(section="7.3.7")),
        ("wrong source pin",lambda p:p["operations"][0]["detail_locator"].update(sha256="0"*64)),
        ("later convention substituted",lambda p:p["operations"][1]["obligation_evidence"].pop()),
        ("unsupported code imported",lambda p:p["operations"][0]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("unsupported matcher",lambda p:p["operations"][0].update(unsupported_response={"status":404})),
        ("mandatory duty inferred",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional duty inferred",lambda p:p["operations"][1].update(obligation="OPTIONAL")),
        ("legacy trigger",lambda p:p["operations"][1].update(condition={"fact":"confirmed_support","equals":True})),
        ("GET Subscribe",lambda p:p["operations"][1].update(transport_method="GET")),
        ("read-only Subscribe",lambda p:p["operations"][1].update(invocation_effect="read_only")),
        ("auto probe",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("HTTP ACK invented",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("XML ACK invented",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("heartbeat imported",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("cross instance scope",lambda p:p["normative_scope_review"].update(provider_scope="all_vehicle")),
        ("historical minimum waived",lambda p:p["service_presence"].update(minimum_instances=0)),
        ("later exception denied",lambda p:p["service_presence"]["later_publication_exceptions"][0].update(static_assignment_minimum=1)),
        ("retroactive omission",lambda p:p["service_presence"].update(scope="all_publications_static_assignment")),
        ("parallel instances",lambda p:p["service_presence"].update(maximum_instances=2)),
        ("unknown context manufacturer fault",lambda p:p["service_presence"].update(unknown_context_manufacturer_fault_allowed=True)),
        ("callback root invented",lambda p:p["operations"][4]["callback_context"].update(payload_schema_ref={"root":"ServiceStatusResponse"})),
        ("unsafe subscription probe policy",lambda p:p["operations"][1].update(probe_policy="passive_only")),
        ("later response compositor",lambda p:p["operations"][2]["response_context"].update(compositor="sequence")),
    ]
    for name,mutate in controls:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try:
            verify_sysmgmt(trial)
        except (ValueError,ValidationError):
            print("OK  SystemManagement V1.0 negative control rejected:",name)
        else:
            raise ValueError("negative control accepted: "+name)
    print("PASSED: SystemManagement V1.0 six reviewed unresolved rows, two exact selected roots, 34 negative controls; no probes")
