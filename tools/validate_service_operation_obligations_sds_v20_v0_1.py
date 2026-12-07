#!/usr/bin/env python3
"""Independent SDS V2.0 static audit and synthetic conditions; no live evaluator."""
from pathlib import Path
from itertools import product
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from validate_service_operation_obligations_v0_1 import condition_truth

ROOT = Path(__file__).resolve().parents[1]
SDS20 = "sdk_manifest/service_operation_obligations_sds_v20_v0.1.json"
SDS20_SCHEMA = "sdk_manifest/service_operation_obligations_sds_v20_v0.1.schema.json"
SDS20_VALIDATOR = "tools/validate_service_operation_obligations_sds_v20_v0_1.py"
S = "SystemDocumentationService"
PID = "xsd:SystemDocumentationService@2.0:official"
SX, CX, EX = "IBIS-IP_SystemDocumentationService_V2.0.xsd", "IBIS-IP_common_V2.0.xsd", "IBIS-IP_Enumerations_V2.0.xsd"
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
BLOBS = {SX:"ab959dddbfa2b8ca420af1b079501f94cff38051", CX:"8608e3dcd665c197c34da7f6ec6af5a3758da164", EX:"27e3c183b00381d959622d13c10543123af8eef6"}
B20, B21, COMMON = "VDV301-2_BASE_V2.0", "VDV301-2_BASE_V2.1", "COMMON_V2.0"
SOURCES = (B20,B21)
ROLE = "client_request_provider_immediate_response"
FACTS = ("same_provider.same_profile.sds_configuration_provider_role_confirmed", "system_management_startup_context_confirmed", "applicable_sds_v20_base_publication_confirmed")
CONDITION = {"all":[{"fact":f,"equals":True} for f in FACTS]}
NAMES = ("GetSystemConfiguration", "SubscribeSystemConfiguration", "UnsubscribeSystemConfiguration", "StoreSystemConfiguration", "StoreLogMessages", "RetrieveLogMessages")
KINDS = ("query", "subscribe", "unsubscribe", "store", "store", "retrieve")
EFFECTS = ("read_only", "subscription_create", "subscription_remove", "configuration_write", "log_write", "read_only")
REQUESTS = (None, "SubscribeRequestStructure", "UnsubscribeRequestStructure", "SystemDocumentationService.StoreSystemConfigurationRequestStructure", "SystemDocumentationService.StoreLogMessagesRequestStructure", "SystemDocumentationService.RetrieveLogMessagesRequestStructure")
RESPONSES = ("SystemDocumentationService.GetSystemConfigurationResponseStructure", "SubscribeResponseStructure", "UnsubscribeResponseStructure", "DataAcceptedResponseStructure", "DataAcceptedResponseStructure", "SystemDocumentationService.RetrieveLogMessagesResponseStructure")
GLOBALS = ["SystemDocumentationService.GetSystemConfigurationResponse","SystemDocumentationService.StoreSystemConfigurationRequest","SystemDocumentationService.RetrieveLogMessagesRequest","SystemDocumentationService.RetrieveLogMessagesResponse","SystemDocumentationService.StoreLogMessagesRequest"]
DETAIL_PAGES = [[[99,100],[113]],[[100],[113]],[[100],[113]],[[100],[113,114]],[[100,101],[114]],[[101],[114]]]
DETAIL_TABLES = [("Tabelle 29–30","Tabelle 54–55"),(None,None),(None,None),("Tabelle 31","Tabelle 56"),("Tabelle 32","Tabelle 57"),("Tabelle 33–35","Tabelle 58–60")]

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

def member(name, typ, minimum="1", maximum="1"):
    return name,typ,minimum,maximum

def enum(root, name):
    return [e.get("value") for e in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]

def verify_sds20(data):
    schema = load(SDS20_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p = data["profiles"][0]
    require((p["profile_id"],p["service"],p["service_version"],p["xsd_authority"],p["service_xsd"],p["service_xsd_blob"],p["dependency_closure"])==(PID,S,"2.0","official",SX,BLOBS[SX],BLOBS),"selected V2.0 profile")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official route")
    s,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({x.get("schemaLocation") for x in s.findall("xs:include",NS)}=={CX,EX} and {x.get("schemaLocation") for x in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact closure")
    actual={x.get("name"):x.get("type") for x in s.findall("xs:element",NS)}
    group=s.find("xs:group[@name='SystemDocumentationServiceGroup']/xs:sequence",NS)
    expected={n:n+"Structure" for n in GLOBALS}
    require(group is not None and actual==expected and {x.get("name"):x.get("type") for x in group.findall("xs:element",NS)}==expected and len(s.findall("xs:element",NS))==len(group.findall("xs:element",NS))==5 and len(s.findall("xs:group",NS))==1,"five exact service globals and local members")
    require(not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"Common and Enum have no global elements")
    service_types = set(REQUESTS[3:])|{RESPONSES[0],RESPONSES[5],S+".SystemConfigurationData",S+".LogMessageData"}
    require({x.get("name") for x in s.findall("xs:complexType",NS)}==service_types,"seven exact named types")
    error=member("OperationErrorMessage","IBIS-IP.string")
    require(members(s,RESPONSES[0],"choice")==[member("SystemConfiguration",S+".SystemConfigurationData"),error],"Get exact exclusive response")
    require(members(s,RESPONSES[5],"choice")==[member("LogMessageData",S+".LogMessageData"),error],"Retrieve exact exclusive response")
    lists=[member("ServiceStartList","ServiceStartListStructure"),member("DeviceSpecificationList","DeviceSpecificationListStructure")]
    require(members(s,S+".SystemConfigurationData","sequence")==[member("TimeStamp","IBIS-IP.dateTime")]+lists+[member("HeartbeatInterval","IBIS-IP.duration","0")],"selected Get heartbeat duration")
    require(members(s,REQUESTS[3],"sequence")==lists+[member("HeartbeatInterval","IBIS-IP.duration","0")],"selected Store heartbeat duration")
    require(members(s,REQUESTS[4],"sequence")==[member("LogMessage","LogMessageStructure","0","unbounded"),member("DataVersion","DataVersionStructure","0","unbounded")],"both log store lists 0:*")
    require(members(s,REQUESTS[5],"sequence")==[member("InformationType","SystemDocumentationInformationEnumeration"),member("NumberOfEntries","IBIS-IP.int")],"mandatory Retrieve wrapper fields")
    require(members(s,S+".LogMessageData","sequence")==[member("TimeStamp","IBIS-IP.dateTime"),member("Message","MessageStructure","1","unbounded")],"Retrieve Message 1:*")
    require(members(c,"ServiceStartListStructure","sequence")==[member("ServiceIdentification","ServiceIdentificationStructure","1","unbounded")],"configuration start list 1:*")
    require(members(c,"ServiceStartStructure","sequence")==[member("ServiceIdentification","ServiceIdentificationStructure"),member("Autostart","IBIS-IP.boolean")],"separate Autostart")
    require(members(c,"DeviceSpecificationListStructure","sequence")==[member("DeviceSpecification","DeviceSpecificationStructure","1","unbounded")],"device list 1:*")
    require(members(c,"ServiceIdentificationStructure","sequence")==[member("Service","ServiceSpecificationStructure"),member("Device","DeviceSpecificationStructure")],"outer Service")
    require(members(c,"LogMessageStructure","sequence")==[member("MessageProvider","DeviceSpecificationStructure"),member("Message","MessageStructure")],"Message not MessageBody")
    require(members(c,"MessageStructure","sequence")==[member("Message-ID","IBIS-IP.int"),member("TimeStamp","IBIS-IP.dateTime"),member("MessageType","MessageTypeEnumeration"),member("MessageText","IBIS-IP.string")],"exact message")
    require(members(c,"DataVersionStructure","sequence")==[member("DataType","IBIS-IP.string"),member("VersionRef","IBIS-IP.NMTOKEN")],"data version")
    require(members(c,"DataAcceptedResponseStructure","choice")==[member("DataAcceptedResponseData","DataAcceptedResponseDataStructure"),error],"immediate exclusive Store response")
    require(members(c,"DataAcceptedResponseDataStructure","sequence")==[member("TimeStamp","IBIS-IP.dateTime"),member("DataAccepted","IBIS-IP.boolean"),member("ErrorCode","ErrorCodeEnumeration","0"),member("ErrorInformation","IBIS-IP.string","0")],"exact Store response data")
    for typ,primitive in (("string","string"),("int","int"),("double","double"),("duration","duration"),("boolean","boolean"),("dateTime","dateTime"),("NMTOKEN","NMTOKEN")):
        require(members(c,"IBIS-IP."+typ,"sequence")==[member("Value","xs:"+primitive),member("ErrorCode","ErrorCodeEnumeration","0")],"exact wrapper "+typ)
    for verb in ("Subscribe","Unsubscribe"):
        require(members(c,verb+"RequestStructure","sequence")==[member("Client-IP-Address","IBIS-IP.string"),member("ReplyPort","IBIS-IP.int","0"),member("ReplyPath","IBIS-IP.string","0")],"exact generic request")
        require(members(c,verb+"ResponseStructure","choice")==[member("Active","IBIS-IP.boolean"),error],"exclusive response, no heartbeat")
    require(enum(e,"MessageTypeEnumeration")==["Status","Warning","Error"],"exact message types")
    require(enum(e,"SystemDocumentationInformationEnumeration")==["ErrorMessage","StatusMessage","WarningMessage","All"],"exact filter types")
    require(enum(e,"ErrorCodeEnumeration")==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"no OperationNotSupported")
    pins={x["source_id"]:x["expected_sha256"] for x in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    require(p["document_source_ids"]==list(SOURCES) and p["supplemental_source_ids"]==[COMMON],"only applicable later editions")
    def check_locs(x):
        if isinstance(x,dict):
            if "printed_pages" in x:
                require(x["source_id"] in set(SOURCES)|{COMMON} and pins[x["source_id"]]==x["sha256"],"registered exact source pin")
            for v in x.values(): check_locs(v)
        elif isinstance(x,list):
            for v in x: check_locs(v)
    check_locs(p)
    presence=p["service_presence"]
    require(presence["obligation"]=="MANDATORY" and presence["minimum_instances"]==presence["maximum_instances"]==1 and presence["scope"]=="applicable_base_v20_or_v21_centrally_managed_system_after_completed_automatic_base_service_startup" and presence["actual_publication_and_architecture_required"] is True and presence["unknown_context_manufacturer_fault_allowed"] is False,"scoped central presence")
    static=presence["static_assignment_omission"]
    require(static["permitted"] is True and static["minimum_instances"]==0 and static["maximum_instances"] is None and static["implemented_provider_endpoint_exemption_inferred"] is False,"static omission not endpoint exemption")
    pack=p["selected_packaging_review"]
    require(pack["selected_release_tags"]==["VDV-301-2.0","VDV-301-2.1"] and pack["selected_service_named_types"]==7 and pack["selected_service_globals"]==pack["selected_service_group_members"]==GLOBALS and not pack["common_global_elements"] and not pack["enumeration_global_elements"] and pack["root_adapter_inferred"] is False and pack["successor_alias_allowed"] is False,"exact selected packaging")
    norm=p["normative_scope_review"]
    require(norm["group_applicability"]=="UNRESOLVED" and norm["independent_family_baseline"]=="CONDITIONAL" and norm["condition_evidence_must_be_independent"] is True and norm["false_or_unknown_condition_fault_allowed"] is False,"independent conditional duty")
    require(norm["condition_fact_contract"]==dict(scope="same_deployment_provider_exact_profile_interaction_role",provenance="independent_confirmed_evidence_required",facts=list(FACTS),applicable_publications=list(SOURCES),unknown_or_conflicting="nontrigger",observed_support_is_not_role_evidence=True,group_applicability_inferred=False),"exact condition fact contract")
    def loc_keys(locs):
        return [(l["source_id"],l["printed_pages"],l["section"]) for l in locs]
    require(loc_keys(presence["evidence"])==[(B20,[68,69],"5.2.1.1"),(B21,[69,70],"5.2.1.1")] and loc_keys(static["evidence"])==[(B20,[67,68],"5.2"),(B21,[68,69],"5.2")],"independent architecture evidence")
    behavior=norm["behavioral_evidence"]
    require(behavior["configuration_editability"]["state"]=="functional_requirement_endpoint_duty_unresolved" and behavior["retrieve_last_ten"]["state"]=="contextual_requirement_endpoint_duty_unresolved" and behavior["retrieve_last_ten"]["exact_response_count_inferred"] is False and behavior["retrieve_last_ten"]["retention_cap_inferred"] is False,"positive behavioral evidence retained")
    require(loc_keys(behavior["configuration_editability"]["evidence"])==[(B20,[58,59],"5.1.1"),(B21,[59,60],"5.1.1")],"both direct editability clauses")
    require(loc_keys(behavior["retrieve_last_ten"]["evidence"])==[(B20,[47,48],"4.1.2.1.5"),(B21,[48,49],"4.1.2.1.5")],"both last-ten clauses")
    require([o["operation"] for o in p["operations"]]==list(NAMES),"exact six operations")
    for i,row in enumerate(p["operations"]):
        req,resp=REQUESTS[i],RESPONSES[i]
        def ref(t):
            if t is None: return None
            service=t.startswith(S+".")
            return dict(filename=SX if service else CX,root=t[:-9] if service else None,type=t,declaration_scope="service_global_element" if service else "common_type_only")
        require((row["data_family"],row["interaction_role"],row["operation_kind"],row["invocation_effect"])==("SystemConfiguration" if i<4 else "LogMessages",ROLE,KINDS[i],EFFECTS[i]),"exact family/role/effect")
        require(row["literal_inventory_name"]==NAMES[i] and row["inventory_optionality"]=="unmarked","literal unmarked inventory")
        invs=[row["inventory_locator"]]+row["comparison_inventory_locators"]
        require([(l["source_id"],l["printed_pages"],l["table"]) for l in invs]==[(B20,[99],"Tabelle 28"),(B21,[112],"Tabelle 53")],"two exact inventory tables")
        details=[row["detail_locator"]]+row["comparison_detail_locators"]
        require([(l["source_id"],l["printed_pages"],l["table"]) for l in details]==[(src,pages,table) for src,pages,table in zip(SOURCES,DETAIL_PAGES[i],DETAIL_TABLES[i])],"exact details")
        require((row["documented_request_type"],row["documented_response_type"])==(req,resp) and row["request_schema_ref"]==ref(req) and row["immediate_response_schema_ref"]==ref(resp),"exact global or common-type refs")
        roots=[ref(t)["root"] for t in (req,resp) if t and t.startswith(S+".")]
        require(row["xsd_structure"]==dict(service_group_members=roots,service_global_elements=roots,common_types=[t for t in (req,resp) if t and not t.startswith(S+".")],get_request_default_anytype=False),"no implicit root adapter")
        require(row["transport_method"]==("GET" if i==0 else "POST") and row["selection_parameters"]==(["InformationType","NumberOfEntries"] if i==5 else []),"exact HTTP and selection parameters")
        require(row["response_context"]==dict(compositor="choice",operation_error_path="OperationErrorMessage/ErrorCode",mandatory_value_in_error_wrapper=True,operation_not_supported_enum_allowed=False,universal_unsupported_encoding_established=False,data_accepted_error_path="DataAcceptedResponseData/ErrorCode" if i in (3,4) else None,documented_missing_availability_code=None,unsupported_representation_state="UNRESOLVED"),"exact response contract")
        cb=row["callback_context"]
        require((cb is not None)==(i==1),"callback only on registration")
        if cb:
            require(cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED" and cb["heartbeat_member_in_immediate_response"] is False and cb["change_notification_documented"] is True,"no inferred callback/ACK/heartbeat")
        duty="CONDITIONAL" if i==0 else "UNRESOLVED"
        require(row["obligation"]==duty and row["condition"]==(CONDITION if i==0 else None) and row["review_state"]==("obligation_verified" if i==0 else "obligation_reviewed_unresolved"),"exact independent duty")
        require(row["unsupported_response"] is None and row["automatic_probe_allowed"] is False and row["probe_policy"]==("passive_only" if i in (0,5) else "explicit_opt_in_required"),"independent safety")
        require(row["normative_review"]==dict(independent_baseline=duty,group_application="conditional_shared_model_only" if i<3 else "not_subscription_family_member",client_invocation_duty_established=False,condition_false_or_unknown_fault_allowed=False),"no implicit group applicability")
    getlocs=loc_keys(p["operations"][0]["obligation_evidence"])
    require(all(x in getlocs for x in [(B20,[58,59],"5.1.1"),(B21,[59,60],"5.1.1"),(B20,[70],"5.2.1.3.1"),(B21,[71],"5.2.1.3.1")]),"independent later Get authority")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=6,obligations_terminal=1,obligations_unresolved=5,automatic_probes_allowed=0,obligations_reviewed=6),"exact counts")

# Synthetic scoped records only, not a runtime evidence ingestion interface.
SCOPE_FIELDS=("deployment","provider","profile","service","family","role","publication")
TARGET=dict(deployment="fixture-deployment",provider="fixture-provider",profile=PID,service=S,family="SystemConfiguration",role=ROLE)

def fixture_context(records, target):
    if target.get("publication") not in SOURCES:
        return {}
    facts={}
    for fact in FACTS:
        values={r["value"] for r in records if r.get("fact")==fact
                and all(r.get(k)==target[k] for k in SCOPE_FIELDS)
                and r.get("origin")=="independent"
                and isinstance(r.get("evidence_id"),str) and r["evidence_id"].strip()
                and type(r.get("value")) is bool}
        if len(values)==1: facts[fact]=next(iter(values))
    return facts

def test_sds20_conditions(data):
    expr=data["profiles"][0]["operations"][0]["condition"]
    counts=dict(partial=0,nulls=0,malformed=0,wrong_scope=0,nonindependent=0,conflict=0,missing_provenance=0,unrelated=0,wrong_publication=0)
    for publication in SOURCES:
        target=dict(TARGET,publication=publication)
        def evidence(f,v):
            return dict(target,fact=f,value=v,origin="independent",evidence_id="fixture:"+f)
        def evaluate(records):
            return condition_truth(expr,fixture_context(records,target))
        for values in product((None,False,True),repeat=3):
            expected=False if False in values else None if None in values else True
            records=[evidence(f,v) for f,v in zip(FACTS,values) if v is not None]
            require(evaluate(records) is expected,"partial independent conjunction")
            counts["partial"]+=1
            require(evaluate([evidence(f,v) for f,v in zip(FACTS,values)]) is expected,"null context")
            counts["nulls"]+=1
        complete=[evidence(f,True) for f in FACTS]
        require(evaluate(complete) is True,"all three independently confirmed in exact edition")
        for i,f in enumerate(FACTS):
            for invalid in (0,1,"true","false",None,[],{}):
                records=copy.deepcopy(complete);records[i]["value"]=invalid
                require(evaluate(records) is None,"malformed context")
                counts["malformed"]+=1
            for k in SCOPE_FIELDS:
                records=copy.deepcopy(complete);records[i][k]="wrong:"+target[k]
                require(evaluate(records) is None,"wrong context scope "+k)
                counts["wrong_scope"]+=1
            for origin in ("inferred","schema","inventory","discovery","observed_support","normative_duty"):
                records=copy.deepcopy(complete);records[i]["origin"]=origin
                require(evaluate(records) is None,"nonindependent context")
                counts["nonindependent"]+=1
            require(evaluate(complete+[evidence(f,False)]) is None,"conflicting context")
            counts["conflict"]+=1
            records=copy.deepcopy(complete);records[i].pop("evidence_id")
            require(evaluate(records) is None,"missing provenance")
            counts["missing_provenance"]+=1
        for fact in ("same_provider.same_profile.confirmed_support.GetSystemConfiguration","same_provider.same_profile.confirmed_support.SubscribeSystemConfiguration","same_provider.same_profile.confirmed_support.UnsubscribeSystemConfiguration","discovered_sds_v20","applicable_historical_sds_v10_publication_confirmed"):
            require(evaluate([evidence(fact,True)]) is None,"support/discovery/historical publication not role or applicability")
            counts["unrelated"]+=1
        for wrong in ("VDV301-2_V1.0_DE","VDV301-2_V1.0_EN",COMMON,None,next(x for x in SOURCES if x!=publication)):
            records=[dict(z,publication=wrong) for z in complete]
            require(evaluate(records) is None,"different or missing publication")
            counts["wrong_publication"]+=1
    require(counts==dict(partial=54,nulls=54,malformed=42,wrong_scope=42,nonindependent=36,conflict=6,missing_provenance=6,unrelated=10,wrong_publication=10),"exact scoped coverage")
    print("PASSED: SDS V2.0 independent condition fixtures",sum(counts.values()),counts,"; two all-true edition assertions; no live evaluator or verdict")

def test_sds20_negative_controls(data):
    op=lambda p,i:p["operations"][i]
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({EX:"0"*40})),
        ("historical profile",lambda p:p.update(profile_id="xsd:SystemDocumentationService@1.0:official")),
        ("wrong source edition",lambda p:op(p,0)["inventory_locator"].update(source_id="VDV301-2_V1.0_DE")),
        ("wrong source pin",lambda p:op(p,0)["inventory_locator"].update(sha256="0"*64)),
        ("wrong inventory page",lambda p:op(p,0)["inventory_locator"].update(printed_pages=[64])),
        ("wrong comparison page",lambda p:op(p,5)["comparison_detail_locators"][0].update(printed_pages=[113])),
        ("missing operation",lambda p:p["operations"].pop()),
        ("alias operation",lambda p:op(p,0).update(operation="GetConfiguration")),
        ("Get invented request",lambda p:op(p,0).update(request_schema_ref=op(p,3)["request_schema_ref"])),
        ("historical type-only Get",lambda p:op(p,0)["immediate_response_schema_ref"].update(root=None,declaration_scope="service_type_only")),
        ("invented Subscribe root",lambda p:op(p,1)["request_schema_ref"].update(root="SubscribeRequest")),
        ("invented Store response root",lambda p:op(p,3)["immediate_response_schema_ref"].update(root="DataAcceptedResponse")),
        ("missing Retrieve root",lambda p:op(p,5)["xsd_structure"]["service_global_elements"].pop()),
        ("wrong group member",lambda p:op(p,5)["xsd_structure"]["service_group_members"].append("RetrieveLogMessages")),
        ("wrong transport",lambda p:op(p,5).update(transport_method="GET")),
        ("missing selection",lambda p:op(p,5)["selection_parameters"].pop()),
        ("unconditional Get",lambda p:op(p,0).update(obligation="MANDATORY")),
        ("historical publication trigger",lambda p:op(p,0)["condition"]["all"][2].update(fact="applicable_historical_sds_v10_publication_confirmed")),
        ("observed support trigger",lambda p:op(p,0)["condition"]["all"][0].update(fact="same_provider.same_profile.confirmed_support.GetSystemConfiguration")),
        ("wrong scope trigger",lambda p:op(p,0)["condition"]["all"][0].update(fact="other_provider.same_profile.sds_configuration_provider_role_confirmed")),
        ("partial conjunction",lambda p:op(p,0)["condition"]["all"].pop()),
        ("standalone Subscribe trigger",lambda p:op(p,1).update(condition=CONDITION)),
        ("optional Store",lambda p:op(p,3).update(obligation="OPTIONAL")),
        ("lost review",lambda p:op(p,4).update(review_state="inventory_verified_obligation_pending")),
        ("invented unsupported encoding",lambda p:op(p,0).update(unsupported_response={"representation":"OperationNotSupported"})),
        ("unsafe probe",lambda p:op(p,0).update(automatic_probe_allowed=True)),
        ("unsafe write policy",lambda p:op(p,3).update(probe_policy="passive_only")),
        ("invented XML ACK",lambda p:op(p,1)["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("invented HTTP ACK",lambda p:op(p,1)["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("invented heartbeat",lambda p:op(p,1)["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("invented callback root",lambda p:op(p,1)["callback_context"].update(payload_schema_ref=op(p,0)["immediate_response_schema_ref"])),
        ("wrong response choice",lambda p:op(p,2)["response_context"].update(compositor="sequence")),
        ("static exemption removed",lambda p:p["service_presence"]["static_assignment_omission"].update(permitted=False)),
        ("static endpoint exemption",lambda p:p["service_presence"]["static_assignment_omission"].update(implemented_provider_endpoint_exemption_inferred=True)),
        ("static maximum invented",lambda p:p["service_presence"]["static_assignment_omission"].update(maximum_instances=1)),
        ("unscoped presence",lambda p:p["service_presence"].update(actual_publication_and_architecture_required=False)),
        ("fault on unknown",lambda p:p["normative_scope_review"].update(false_or_unknown_condition_fault_allowed=True)),
        ("lost editability",lambda p:p["normative_scope_review"]["behavioral_evidence"].pop("configuration_editability")),
        ("exact ten inferred",lambda p:p["normative_scope_review"]["behavioral_evidence"]["retrieve_last_ten"].update(exact_response_count_inferred=True)),
        ("retention inferred",lambda p:p["normative_scope_review"]["behavioral_evidence"]["retrieve_last_ten"].update(retention_cap_inferred=True)),
        ("group applicability inferred",lambda p:p["normative_scope_review"].update(group_applicability="MANDATORY")),
        ("root adapter invented",lambda p:p["selected_packaging_review"].update(root_adapter_inferred=True)),
        ("Common V2.1 substituted",lambda p:p["normative_scope_review"].update(selected_dependency_version="2.1")),
    ]
    for name,mutate in controls:
        trial=copy.deepcopy(data);mutate(trial["profiles"][0])
        try: verify_sds20(trial)
        except (ValueError,ValidationError): print("OK  SDS V2.0 negative control rejected:",name)
        else: raise ValueError("SDS V2.0 negative control accepted: "+name)
    require(len(controls)==43,"exact dedicated negative control count")
    print("PASSED: SDS V2.0",len(controls),"negative controls")

def main():
    data=load(SDS20)
    verify_sds20(data)
    test_sds20_conditions(data)
    test_sds20_negative_controls(data)
    return 0

if __name__=="__main__":
    raise SystemExit(main())
