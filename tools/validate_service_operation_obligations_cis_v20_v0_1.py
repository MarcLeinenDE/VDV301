#!/usr/bin/env python3
"""Independent CIS V2.0 global/type/locator audit. Synthetic controls, no live use."""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
CIS20 = "sdk_manifest/service_operation_obligations_cis_v20_v0.1.json"
CIS20_SCHEMA = "sdk_manifest/service_operation_obligations_cis_v20_v0.1.schema.json"
CIS20_VALIDATOR = "tools/validate_service_operation_obligations_cis_v20_v0_1.py"
S = "CustomerInformationService"
PID = "xsd:CustomerInformationService@2.0:official"
SX, CX, EX = "IBIS-IP_CustomerInformationService_V2.0.xsd", "IBIS-IP_common_V2.0.xsd", "IBIS-IP_Enumerations_V2.0.xsd"
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
BLOBS = {"IBIS-IP_CustomerInformationService_V2.0.xsd":"fa8f0a51ad5f612660c9532c8557ad1ca473a908","IBIS-IP_common_V2.0.xsd":"8608e3dcd665c197c34da7f6ec6af5a3758da164","IBIS-IP_Enumerations_V2.0.xsd":"27e3c183b00381d959622d13c10543123af8eef6"}
PINS = {"CIS_V2.0":"d4a4a0ab89b1dfbf47a2d69e5bd73ec511bb515fff0c147794087ed0ebbecf3d","COMMON_V2.0":"23806f025d0412c1b5f9c2ac98ee3cd0c1c08cc97aba4f0dd2eb88c485182088","VDV301-2_BASE_V2.0":"fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37","VDV301-2_BASE_V2.1":"685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a","VDV301-2_V1.0_EN":"e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7","VDV301-2_V1.0_DE":"2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75"}
CIS, COMMON, B20, B21 = "CIS_V2.0", "COMMON_V2.0", "VDV301-2_BASE_V2.0", "VDV301-2_BASE_V2.1"
ROLE = "client_request_provider_immediate_response"
FAMILIES = ["AllData","CurrentAnnouncement","CurrentConnectionInformation","CurrentDisplayContent","CurrentStopPoint","CurrentStopIndex","TripData","VehicleData"]
VERBS = ("Get","Subscribe","Unsubscribe")
ROOTS = [S+".Get"+f+"Response" for f in FAMILIES]+[S+".RetrievePartialStopSequenceRequest",S+".RetrievePartialStopSequenceResponse"]
INVENTORY_PAGES = [[10],[10],[10],[10],[11],[11],[11],[11]]
GET_PAGES = [[12,13],[13,14],[14,15],[15,16],[16],[17],[18],[18,19]]
SUB_PAGES = [13,14,15,16,17,17,18,19]
DATA_NAMES = ("AllData","CurrentAnnouncementData","CurrentConnectionInformationData","CurrentDisplayContentData","CurrentStopPointData","CurrentStopIndexData","TripData","VehicleData")
CHILD_NAMES = ("AllData","CurrentAnnouncementData","CurrentConnectionData","CurrentDisplayContentData","CurrentStopPointData","CurrentStopIndexData","TripData","VehicleData")
ERRORS = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]

def require(ok, message):
    if not ok: raise ValueError(message)

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def blob(path):
    raw = (ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typ, compositor):
    node = root.find(f"xs:complexType[@name='{typ}']/xs:{compositor}", NS)
    require(node is not None, "missing type/compositor "+typ)
    return [(e.get("name"),e.get("type"),e.get("minOccurs","1"),e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]

def member(name, typ, minimum="1", maximum="1"):
    return name,typ,minimum,maximum

def enum(root,name):
    return [e.get("value") for e in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]

def loc(source,pages,section,table=None):
    return dict(source_id=source,sha256=PINS[source],printed_pages=pages,section=section,table=table)

def ref_type(typ):
    if typ is None: return None
    service = typ.startswith(S+".")
    return dict(filename=SX if service else CX,root=typ[:-len("Structure")] if service else None,type=typ,declaration_scope="service_global_element" if service else "common_type_only")

def verify_cis20(data):
    schema=load(CIS20_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require((p["profile_id"],p["service"],p["service_version"],p["xsd_authority"],p["service_xsd"],p["service_xsd_blob"],p["dependency_closure"])==(PID,S,"2.0","official",SX,BLOBS[SX],BLOBS),"exact V2.0 identity")
    require(all(blob(f)==h for f,h in BLOBS.items()),"selected bytes")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official route")
    s,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({n.get("schemaLocation") for n in s.findall("xs:include",NS)}=={CX,EX} and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact closure")
    require([n.get("name") for n in s.findall("xs:element",NS)]==ROOTS and all(not z.findall("xs:element",NS) for z in (c,e)),"exact service globals, no Common/Enum globals")
    require([(n.get("name"),n.get("type")) for n in s.findall("xs:element",NS)]==[(n,n+"Structure") for n in ROOTS],"exact global types")
    require([n.get("name") for n in s.findall("xs:group",NS)]==["CustomerInformationServiceOperations","VehicleInformationGroup"],"exact service operation and data groups")
    operation_group=s.find("xs:group[@name='CustomerInformationServiceOperations']/xs:sequence",NS)
    require(operation_group is not None and [(n.get("name"),n.get("type")) for n in operation_group.findall("xs:element",NS)]==[(n,n+"Structure") for n in ROOTS],"exact local operation group declarations")
    group=s.find("xs:group[@name='VehicleInformationGroup']/xs:sequence",NS)
    require(group is not None,"vehicle group")
    require([(n.get("name"),n.get("type"),n.get("minOccurs","1"),n.get("maxOccurs","1")) for n in group.findall("xs:element",NS)]==[member("RouteDeviation","RouteDeviationEnumeration"),member("DoorState","DoorOpenStateEnumeration","0"),member("InPanic","IBIS-IP.boolean","0"),member("VehicleStopRequested","IBIS-IP.boolean","0"),member("ExitSide","ExitSideEnumeration","0"),member("MovingDirectionForward","IBIS-IP.boolean","0"),member("VehicleMode","VehicleModeEnumeration","0"),member("SpeakerActive","IBIS-IP.boolean","0"),member("StopInformationActive","IBIS-IP.boolean","0")],"exact nine-member vehicle group")
    named={S+".Get"+f+"ResponseStructure" for f in FAMILIES}|{S+"."+n for n in DATA_NAMES}|{S+".RetrievePartialStopSequence"+suffix for suffix in ("RequestStructure","ResponseStructure")}|{S+".PartialStopSequenceData"}
    require(len(named)==19 and {n.get("name") for n in s.findall("xs:complexType",NS)}==named,"19 named types")
    error=member("OperationErrorMessage","IBIS-IP.string")
    for f,child,typ in zip(FAMILIES,CHILD_NAMES,DATA_NAMES):
        require(members(s,S+".Get"+f+"ResponseStructure","choice")==[member(child,S+"."+typ),error],"exact Get choice "+f)
    ts=member("TimeStamp","IBIS-IP.dateTime")
    vehicle=member("VehicleRef","IBIS-IP.NMTOKEN")
    language=member("DefaultLanguage","IBIS-IP.language")
    index=member("CurrentStopIndex","IBIS-IP.int")
    require(members(s,S+".AllData","sequence")==[ts,vehicle,language,member("TripInformation","TripInformationStructure","1","2"),index],"AllData sequence")
    require(members(s,S+".TripData","sequence")==[ts,vehicle,language,member("TripInformation","TripInformationStructure"),index],"TripData single trip")
    require(members(s,S+".VehicleData","sequence")==[ts,vehicle],"VehicleData sequence")
    for t in ("AllData","VehicleData"):
        require([n.get("ref") for n in s.findall(f"xs:complexType[@name='{S}.{t}']/xs:sequence/xs:group",NS)]==["VehicleInformationGroup"],"vehicle group use")
    for typ,child,t in (("CurrentAnnouncementData","CurrentAnnouncement","AnnouncementStructure"),("CurrentConnectionInformationData","CurrentConnection","ConnectionStructure"),("CurrentDisplayContentData","CurrentDisplayContent","DisplayContentStructure"),("CurrentStopPointData","CurrentStopPoint","StopInformationStructure"),("CurrentStopIndexData","CurrentStopIndex","IBIS-IP.int")):
        cardinality={"CurrentConnection":("0","unbounded"),"CurrentDisplayContent":("1","unbounded")}.get(child,("1","1"))
        require(members(s,S+"."+typ,"sequence")==[ts,member(child,t,*cardinality)],"exact data structure/cardinality "+typ)
    require(members(s,S+".RetrievePartialStopSequenceRequestStructure","sequence")==[member("StartingStopIndex","IBIS-IP.int"),member("NumberOfStopPoints","IBIS-IP.int")],"required Retrieve fields")
    require(members(s,S+".RetrievePartialStopSequenceResponseStructure","choice")==[member("PartialStopSequenceData",S+".PartialStopSequenceData"),error],"Retrieve choice")
    require(members(s,S+".PartialStopSequenceData","sequence")==[ts,member("StopSequence","StopSequenceStructure")],"Retrieve data")
    require(members(c,"StopSequenceStructure","sequence")==[member("StopPoint","StopInformationStructure","2","unbounded")],"StopPoint min two, not selection range")
    for verb in ("Subscribe","Unsubscribe"):
        require(members(c,verb+"RequestStructure","sequence")==[member("Client-IP-Address","IBIS-IP.string"),member("ReplyPort","IBIS-IP.int","0"),member("ReplyPath","IBIS-IP.string","0")],"exact generic request")
        require(members(c,verb+"ResponseStructure","choice")==[member("Active","IBIS-IP.boolean"),error],"registration response no heartbeat")
    require(members(c,"DataAcceptedResponseStructure","choice")==[member("DataAcceptedResponseData","DataAcceptedResponseDataStructure"),error],"not callback ACK")
    for t in ("int","string","boolean","NMTOKEN","language","dateTime","nonNegativeInteger","duration","double"):
        require(members(c,"IBIS-IP."+t,"sequence")==[member("Value","xs:"+t),member("ErrorCode","ErrorCodeEnumeration","0")],"primitive wrapper "+t)
    require(members(c,"InternationalTextType","sequence")==[member("Value","xs:string"),member("Language","xs:language"),member("ErrorCode","ErrorCodeEnumeration","0")],"historical primitive text")
    require(members(c,"ConnectionStructure","sequence")==[member("StopRef","IBIS-IP.NMTOKEN"),member("ConnectionRef","IBIS-IP.NMTOKEN"),member("ConnectionType","ConnectionTypeEnumeration"),member("DisplayContent","DisplayContentStructure","0"),member("Platform","IBIS-IP.string","0"),member("ConnectionState","ConnectionStateEnumeration","0"),member("TransportMode","VehicleStructure","0"),member("ExpectedDepartureTime","IBIS-IP.dateTime","0"),member("ScheduledDepartureTime","IBIS-IP.dateTime","0")],"exact V2.0 Connection")
    require(members(c,"TripInformationStructure","sequence")==[member("TripRef","IBIS-IP.NMTOKEN"),member("StopSequence","StopSequenceStructure"),member("LocationState","LocationStateEnumeration","0"),member("TimetableDelay","IBIS-IP.int","0"),member("AdditionalTextMessage","InternationalTextType","0"),member("AdditionalAnnouncement","AdditionalAnnouncementStructure","0","unbounded"),member("RouteDirection","RouteDirectionEnumeration","0")],"exact V2.0 TripInformation, CE-005 retained")
    require(enum(e,"ErrorCodeEnumeration")==ERRORS and enum(e,"RouteDirectionEnumeration")==["Forward","Backward","Clockwise","Counterclockwise","Other"],"exact error and route direction enums")
    require(enum(e,"VehicleModeEnumeration")==["air","bus","coach","ferry","metro","rail","tram","underground"],"case-sensitive vehicle mode")
    packaging=p["selected_packaging_review"]
    require(packaging["original_service_globals"]==packaging["original_service_group_members"]==ROOTS and packaging["selected_release_tags"]==["VDV-301-2.0","VDV-301-2.1"] and not packaging["generic_common_root_adapter_inferred"],"exact selected packaging; no synthetic root")
    require(packaging["current_connection_cardinality"]=="0:*" and packaging["current_display_content_cardinality"]=="1:*" and packaging["selected_vehicle_group_members"]==[n.get("name") for n in group.findall("xs:element",NS)],"exact reviewed changes")
    all_data=p["normative_scope_review"]["all_data_functional_review"]
    require(all_data["evidence"]==loc(CIS,[9],"1.2") and all_data["named_operations"]==["GetAllData","SubscribeAllData"] and all_data["full_data_provision_documented"] and all_data["single_family_often_sufficient_documented"] and all_data["partial_data_for_less_capable_clients_documented"] and not any(all_data[k] for k in ("individual_mandatory_baseline_established","disjunctive_support_baseline_established","permission_to_omit_partial_families_established","independent_full_data_role_predicate_established")),"positive AllData evidence, no inferred minimum or omission permission")
    pins={q["source_id"]:q["expected_sha256"] for q in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    require(all(pins.get(k)==v for k,v in PINS.items()),"actual pinned sources")
    def check_locators(value):
        if isinstance(value,dict):
            if "source_id" in value and "printed_pages" in value:
                require(value["source_id"] in PINS and value["sha256"]==PINS[value["source_id"]],"exact source locator")
            for z in value.values(): check_locators(z)
        elif isinstance(value,list):
            for z in value: check_locators(z)
    check_locators(p)
    names=[v+f for f in FAMILIES for v in VERBS]+["RetrievePartialStopSequence"]
    require([o["operation"] for o in p["operations"]]==names,"25 exact operation names")
    for i,row in enumerate(p["operations"]):
        ret=i==24
        f="PartialStopSequence" if ret else FAMILIES[i//3]
        j=i%3
        v="Retrieve" if ret else VERBS[j]
        name=v+f
        req=S+"."+name+"RequestStructure" if ret else None if j==0 else v+"RequestStructure"
        resp=S+"."+name+"ResponseStructure" if ret or j==0 else v+"ResponseStructure"
        ip=[12] if ret else [10,11] if i==11 else INVENTORY_PAGES[i//3]
        dp=[20] if ret else GET_PAGES[i//3] if j==0 else [SUB_PAGES[i//3]]
        dt="Tables 18–20" if ret else f"Tables {2+2*(i//3)}–{3+2*(i//3)}" if j==0 else None
        section="1.28" if ret else f"1.{4+i}"
        require(row["inventory_locator"]==loc(CIS,ip,"1.2","Table 1") and row["detail_locator"]==loc(CIS,dp,section,dt),"actual table locators "+name)
        require(row["documented_request_type"]==req and row["documented_response_type"]==resp and row["request_schema_ref"]==ref_type(req) and row["immediate_response_schema_ref"]==ref_type(resp),"exact global/type-only mapping "+name)
        mapped=[ref_type(t)["root"] for t in (req,resp) if t and t.startswith(S+".")]
        require(row["xsd_structure"]==dict(service_group_members=mapped,service_global_elements=mapped,common_types=[t for t in (req,resp) if t and not t.startswith(S+".")],get_request_default_anytype=False),"exact service roots, no inferred Common roots")
        require(row["transport_locators"]==[loc(B20,[41,42],"4.1.1"),loc(B21,[42,43],"4.1.1")],"exact transport evidence")
        require(loc(CIS,[9],"1.2") in row["obligation_evidence"],"retain positive functional context")
        if not ret:
            require([l for l in row["obligation_evidence"] if "Get/Subscribe/Unsubscribe" in l["section"]]==[loc(B20,[52],"4.1.3 Konvention zu Get/Subscribe/Unsubscribe"),loc(B21,[53],"4.1.3 Konvention zu Get/Subscribe/Unsubscribe")],"both scoped convention sources")
        require(row["transport_method"]==("GET" if req is None else "POST") and row["selection_parameters"]==(["StartingStopIndex","NumberOfStopPoints"] if ret else []),"exact transport and parameters")
        lifecycle=not ret and j!=0
        require(row["probe_policy"]==("explicit_opt_in_required" if lifecycle else "passive_only") and row["invocation_effect"]==("subscription_create" if lifecycle and j==1 else "subscription_remove" if lifecycle else "read_only"),"invocation safety")
        require(row["obligation"]=="UNRESOLVED" and row["condition"] is None and row["inventory_optionality"]=="unmarked" and row["automatic_probe_allowed"] is False and row["unsupported_response"] is None and row["review_state"]=="obligation_reviewed_unresolved","no unsupported verdict or legacy condition")
        cb=row["callback_context"]
        if lifecycle and j==1:
            require(cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED" and cb["heartbeat_member_in_immediate_response"] is False,"no inferred callback")
        else: require(cb is None,"no invented callback")
        require(row["normative_review"]["group_application"]==("not_a_documented_subscription_triplet" if ret else "conditional_shared_model_only"),"Retrieve separate")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=25,obligations_terminal=0,obligations_unresolved=25,automatic_probes_allowed=0,obligations_reviewed=25),"derived counts")

def test_cis20_negative_controls(data):
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({EX:"0"*40})),
        ("V1.1 alias",lambda p:p.update(profile_id="xsd:CustomerInformationService@1.1:official")),
        ("later Common",lambda p:p["normative_scope_review"].update(selected_dependency_version="2.1")),
        ("wrong service blob",lambda p:p.update(service_xsd_blob="0"*40)),
        ("invented root adapter",lambda p:p["selected_packaging_review"].update(generic_common_root_adapter_inferred=True)),
        ("invented global",lambda p:p["operations"][0]["xsd_structure"]["service_global_elements"].append("CustomerInformationService.GetAllDataRequest")),
        ("invented operation group",lambda p:p["operations"][0]["xsd_structure"]["service_group_members"].append("CustomerInformationService.GetAllDataRequest")),
        ("missing service root",lambda p:p["selected_packaging_review"]["original_service_globals"].pop()),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][3].update(operation="GetAllData")),
        ("short Connection alias",lambda p:p["operations"][6]["immediate_response_schema_ref"].update(type=S+".GetCurrentConnectionResponseStructure")),
        ("short Retrieve alias",lambda p:p["operations"][24]["request_schema_ref"].update(type=S+".RetrievePartialStopRequestStructure")),
        ("invented Get body",lambda p:p["operations"][0].update(request_schema_ref=copy.deepcopy(p["operations"][1]["request_schema_ref"]))),
        ("generic root imported",lambda p:p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest",declaration_scope="global_element")),
        ("wrong source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("wrong inventory page",lambda p:p["operations"][16]["inventory_locator"].update(printed_pages=[10])),
        ("wrong detail page",lambda p:p["operations"][24]["detail_locator"].update(printed_pages=[19])),
        ("exclusive Base edition inferred",lambda p:p["normative_scope_review"].update(exclusive_intended_base_edition="2.0")),
        ("revision substitute",lambda p:p["selected_packaging_review"].update(common_publication_is_executable_substitute=True)),
        ("wrong HTTP method",lambda p:p["operations"][1].update(transport_method="GET")),
        ("GET Retrieve",lambda p:p["operations"][24].update(transport_method="GET")),
        ("missing index",lambda p:p["operations"][24]["selection_parameters"].pop(0)),
        ("missing count",lambda p:p["operations"][24]["selection_parameters"].pop()),
        ("mandatory duty inferred",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional duty inferred",lambda p:p["operations"][1].update(obligation="OPTIONAL")),
        ("legacy trigger",lambda p:p["operations"][1].update(condition={"fact":"confirmed_support","equals":True})),
        ("unsafe automatic probe",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("unsafe passive Subscribe",lambda p:p["operations"][1].update(probe_policy="passive_only")),
        ("unsafe passive Unsubscribe",lambda p:p["operations"][2].update(probe_policy="passive_only")),
        ("mutation read-only",lambda p:p["operations"][1].update(invocation_effect="read_only")),
        ("HTTP ACK invented",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("XML ACK invented",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback root invented",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"type":"DataAcceptedResponseStructure"})),
        ("heartbeat imported",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("unsupported encoding invented",lambda p:p["operations"][0].update(unsupported_response={"status":404})),
        ("unsupported enum invented",lambda p:p["operations"][0]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("unconditional presence",lambda p:p["service_presence"].update(minimum_instances=1)),
        ("singleton imposed",lambda p:p["service_presence"].update(maximum_instances=1)),
        ("cross version support",lambda p:p["normative_scope_review"].update(provider_scope="all_vehicle_cis")),
        ("Retrieve group invented",lambda p:p["operations"][24]["normative_review"].update(group_application="conditional_shared_model_only")),
    ]
    controls += [
        ("AllData baseline inferred",lambda p:p["normative_scope_review"]["all_data_functional_review"].update(individual_mandatory_baseline_established=True)),
        ("AllData disjunction inferred",lambda p:p["normative_scope_review"]["all_data_functional_review"].update(disjunctive_support_baseline_established=True)),
        ("partial families omission permission inferred",lambda p:p["normative_scope_review"]["all_data_functional_review"].update(permission_to_omit_partial_families_established=True)),
        ("AllData evidence removed",lambda p:p["normative_scope_review"]["all_data_functional_review"].update(full_data_provision_documented=False)),
        ("Connection old cardinality",lambda p:p["selected_packaging_review"].update(current_connection_cardinality="1:1")),
        ("Display old cardinality",lambda p:p["selected_packaging_review"].update(current_display_content_cardinality="1:1")),
        ("missing vehicle group field",lambda p:p["selected_packaging_review"]["selected_vehicle_group_members"].pop()),
        ("missing actual response root",lambda p:p["operations"][0]["immediate_response_schema_ref"].update(root=None)),
    ]
    require(len(controls)==48,"exact CIS V2.0 negative control inventory")
    for name,mutate in controls:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_cis20(trial)
        except (ValueError,ValidationError): print("OK  CIS V2.0 negative control rejected:",name)
        else: raise ValueError("CIS V2.0 negative control accepted: "+name)
    print("PASSED: CIS V2.0 25 reviewed unresolved operations; 19 named service types; 10 service globals and local group members; 48 rejected controls; no probes")

if __name__=="__main__":
    data=load(CIS20)
    verify_cis20(data)
    test_cis20_negative_controls(data)
