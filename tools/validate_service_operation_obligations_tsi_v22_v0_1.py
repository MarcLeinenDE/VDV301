#!/usr/bin/env python3
"""Independent TSI V2.2 audit. Exact official closure, synthetic fixtures only."""
import copy
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from lxml import etree
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
TSI22 = "sdk_manifest/service_operation_obligations_tsi_v22_v0.1.json"
TSI22_SCHEMA = "sdk_manifest/service_operation_obligations_tsi_v22_v0.1.schema.json"
TSI22_VALIDATOR = "tools/validate_service_operation_obligations_tsi_v22_v0_1.py"
S = "TrainSetInformationService"
SX, CX, EX = "IBIS-IP_TrainSetInformationService_V2.2.xsd", "IBIS-IP_common_V2.2.xsd", "IBIS-IP_Enumerations_V2.2.xsd"
BLOBS = {"IBIS-IP_TrainSetInformationService_V2.2.xsd":"7ab1f8f892bfcea2a8b8a055f07de92c143356f9","IBIS-IP_common_V2.2.xsd":"468fee6d177e7185dbcd5d3f90cfb114e29e01ae","IBIS-IP_Enumerations_V2.2.xsd":"2a23b512379b18e8f122ac1272cef8229fb86283"}
R, T = S + ".GetTrainSetCompositionResponse", S + ".GetTrainSetCompositionResponseStructure"
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
NAMES = ("GetTrainSetComposition", "SubscribeTrainSetComposition", "UnsubscribeTrainSetComposition")
SOURCE_IDS = set(["TRAINSET_V2.2","VDV301-2_BASE_V2.0","COMMON_V1.0","COMMON_V2.2","VDV301-2_GC_V2.2"])
ERROR_CODES = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid","OperationNotSupported"]
COUPLED = ["None", "A", "B", "A+B"]
STATES = ["Master", "Slave", "Neutral", "Unknown"]
COMMON = [(n,n+"Structure") for n in ("SubscribeRequest","SubscribeResponse","UnsubscribeRequest","UnsubscribeResponse","DataAcceptedResponse")]
ENUMS = [(n+"Submode",n+"SubmodeEnumeration") for n in ("Rail","Coach","Metro","Bus","Tram","Water","Air","Telecabin","Funicular","Taxi","SelfDrive")]

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def blob(path):
    raw = (ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typename, compositor="sequence"):
    node = root.find(f"xs:complexType[@name='{typename}']/xs:{compositor}", NS)
    require(node is not None, "missing compositor "+typename)
    return [dict(name=e.get("name"),type=e.get("type"),min_occurs=e.get("minOccurs","1"),max_occurs=e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]

def pairs(node):
    return [(e.get("name"),e.get("type")) for e in node.findall("xs:element",NS)]

def enum(root,name):
    return [n.get("value") for n in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]

def m(name,typ,mi="1",ma="1"):
    return dict(name=name,type=typ,min_occurs=mi,max_occurs=ma)

def ref(root,typ,service=False):
    return dict(filename=SX if service else CX,root=root,type=typ,declaration_scope="service_global_element" if service else "common_global_element")

def verify_tsi22(data):
    schema=load(TSI22_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require(p["profile_id"]=="xsd:TrainSetInformationService@2.2:official" and p["dependency_closure"]==BLOBS,"exact selected authority")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact closure blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official classification")
    x,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    for node,expected in [(x,[CX]),(c,[EX]),(e,[])]:
        require([n.get("schemaLocation") for n in node.findall("xs:include",NS)]==expected and not node.findall("xs:import",NS),"exact include closure")
    g=x.find("xs:group[@name='TrainSetInformationServiceOperations']/xs:sequence",NS)
    require(g is not None and pairs(g)==pairs(x)==[(R,T)],"one local and one service-global declaration")
    require(pairs(c)==COMMON and pairs(e)==ENUMS,"five Common and eleven Enum globals, not operations")
    require(all(n.get("default")=="unknown" for n in e.findall("xs:element",NS)),"exact Enum global defaults")
    require(enum(x,"CoupledSideEnumeration")==COUPLED and enum(x,"CoachStateEnumeration")==STATES and enum(e,"ErrorCodeEnumeration")==ERROR_CODES,"exact enums")
    for typ,primitive in [("string","string"),("boolean","boolean"),("int","int"),("duration","duration")]:
        require(members(c,"IBIS-IP."+typ)==[m("Value","xs:"+primitive),m("ErrorCode","ErrorCodeEnumeration","0")],"exact wrapper "+typ)
    require(members(c,"DataAcceptedResponseStructure","choice")==[m("DataAcceptedResponseData","DataAcceptedResponseDataStructure"),m("OperationErrorMessage","IBIS-IP.string")],"separate receipt choice")
    fields=[m("CoachType","IBIS-IP.string","0"),m("CoachNumber","IBIS-IP.string"),m("FrontCabin","IBIS-IP.string"),m("RearCabin","IBIS-IP.string"),m("CoachPositionInTrainSet","IBIS-IP.int"),m("CoupledSide","CoupledSideEnumeration","0"),m("CoachState","CoachStateEnumeration")]
    outer=[m("SingleCoach","SingleCoachInATrainSet","1","unbounded")]
    require(members(x,T)==outer and members(x,"SingleCoachInATrainSet")==fields,"exact repeatable coach structure")
    rv=p["tsi_semantic_review"]
    require(rv["coach_fields"]==fields and rv["outer_response_members"]==outer and rv["selected_repeatable_coach_wrapper"] and not rv["historical_tsi001_affected"],"corrected TSI-001 boundary")
    require(rv["selected_service_global_pairs"]==rv["selected_service_group_pairs"]==[[R,T]] and rv["common_global_pairs"]==[list(a) for a in COMMON] and rv["enum_global_pairs"]==[list(a) for a in ENUMS] and (rv["common_global_count"],rv["enum_global_count"],rv["closure_global_count"])==(5,11,17),"manifest global inventory")
    require(rv["selected_error_codes"]==ERROR_CODES and rv["coach_state_values"]==STATES and rv["coupled_side_values"]==COUPLED,"manifest enums")
    pins={z["source_id"]:z["expected_sha256"] for z in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_locs(value):
        if isinstance(value,dict):
            if {"source_id","sha256","printed_pages","section","table"}<=set(value):
                require(value["source_id"] in SOURCE_IDS and value["sha256"]==pins[value["source_id"]] and value["printed_pages"] and all(type(n) is int and n>0 for n in value["printed_pages"]),"exact source locator")
            else:
                for v in value.values():
                    check_locs(v)
        elif isinstance(value,list):
            for v in value:
                check_locs(v)
    check_locs(p)
    scope=p["normative_scope_review"]
    require(scope["selected_dependency_version"]=="2.2" and scope["publication_network"]=="coach_ip_network" and scope["partial_service_and_operation_implementation_explicitly_permitted"] and scope["alternative_composition_solutions_explicitly_permitted"] and not scope["universal_per_device_presence_inferred"] and not scope["discovery_publication"]["trainset_coach_suffix_required"],"independent service scope")
    require(scope["group_applicability"]==scope["independent_family_baseline"]=="UNRESOLVED" and scope["condition_evidence_must_be_independent"] and not scope["false_or_unknown_condition_fault_allowed"],"no unconditional family duty")
    require(rv["ordinary_family_rule"]==dict(get_requires_any=list(NAMES[1:]),subscribe_requires_all=[NAMES[0],NAMES[2]],unsubscribe_requires_all=list(NAMES[:2]),applicability="UNRESOLVED",independent_support_evidence_required=True),"exact ordinary family relationship")
    require(rv["heartbeat_context"]==dict(selected_wrapper="IBIS-IP.duration",offered_interval="optional_nonzero_if_offered",requires_established_subscription=True,absent_or_zero="not_offered",fixed_cadence_inferred=False,automatic_renewal_inferred=False,callback_ack_inferred=False),"conditional heartbeat only")
    require(rv["unsupported_report_context"]==dict(scope="exact_correlated_valid_immediate_lifecycle_ack",path="OperationErrorMessage/ErrorCode",value="OperationNotSupported",standalone_capability_verdict=False,universal_encoding=False),"explicit report, not verdict")
    require(not rv["callback_receipt_inferred"] and not rv["supplemental_runtime_consumption"] and not rv["common_publication_is_executable_substitute"],"no inferred binding or activation")
    require([o["operation"] for o in p["operations"]]==list(NAMES),"exact three operations")
    for i,o in enumerate(p["operations"]):
        v=("Get","Subscribe","Unsubscribe")[i]
        life=i!=0
        request=[m("Client-IP-Address","IBIS-IP.string"),m("ReplyPort","IBIS-IP.int","0"),m("ReplyPath","IBIS-IP.string","0")] if life else []
        response=([m("Active","IBIS-IP.boolean","0" if i==1 else "1")]+([m("Heartbeat","IBIS-IP.duration","0")] if i==1 else [])+[m("OperationErrorMessage","IBIS-IP.string","0")]) if life else outer
        require(o["request_schema_ref"]==(ref(v+"Request",v+"RequestStructure") if life else None) and o["immediate_response_schema_ref"]==(ref(v+"Response",v+"ResponseStructure") if life else ref(R,T,True)),"exact common roots and service response")
        require(o["request_members"]==request and o["response_members"]==response,"exact operation member inventory")
        if life:
            require(members(c,v+"RequestStructure")==request and members(c,v+"ResponseStructure")==response,"exact selected lifecycle sequences")
        require(o["xsd_structure"]==dict(service_group_members=[] if life else [R],service_global_elements=[] if life else [R],common_types=[v+"RequestStructure",v+"ResponseStructure"] if life else [],get_request_default_anytype=False),"no invented service roots")
        require(o["transport_method"]==("POST" if life else "GET") and o["selection_parameters"]==[] and o["data_family"]=="TrainSetComposition","method and ordinary family")
        require(o["obligation"]=="UNRESOLVED" and o["condition"] is None and not o["automatic_probe_allowed"] and o["probe_policy"]==("explicit_opt_in_required" if life else "passive_only") and o["unsupported_response"] is None,"no duty escalation or probes")
        rc=o["response_context"]
        require(rc["compositor"]=="sequence" and rc["operation_error_path"]==("OperationErrorMessage/ErrorCode" if life else None) and rc["operation_not_supported_enum_allowed"]==rc["direct_correlated_report_only"]==life and not rc["universal_unsupported_encoding_established"] and rc["active_cardinality"]==("0:1" if i==1 else "1:1" if i==2 else None) and rc["heartbeat_cardinality"]==("0:1" if i==1 else None),"exact ACK contexts")
        cb=o["callback_context"]
        if i==1:
            require(cb["heartbeat_member_in_immediate_response"] and cb["heartbeat"]=="optional_nonzero_if_offered" and cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED","unresolved callback binding")
        else:
            require(cb is None,"callback only on subscribe")
    docs=load("audit_registry/supplemental_documentation_findings_v0.2.json")
    records=docs["entries"]
    shared=[z for z in records if z["finding_id"]=="TSD-006"]
    require(len(shared)==1 and set(shared[0]["service"].split(" / "))=={S,"TrainSetDataService","TrainSetManagementService"} and len(shared[0]["source_locators"])==14 and len(shared[0]["version_scope"])==2 and shared[0]["sdk_disposition"]["activation_class"]=="no_runtime_diagnostic" and not shared[0]["sdk_disposition"]["active_sdk_consumption"],"single shared documentary identity")
    coupled=[z for z in load("audit_registry/supplemental_findings_v0.1.json")["entries"] if z["finding_id"]=="DRTRAINSET-002"]
    require(len(coupled)==1 and coupled[0]["state"]=="executable_confirmed" and coupled[0]["sdk_disposition"]["activation_class"]=="no_runtime_diagnostic" and not coupled[0]["sdk_disposition"]["active_sdk_consumption"],"CoupledSide scope unchanged")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=3,obligations_terminal=0,obligations_unresolved=3,automatic_probes_allowed=0,obligations_reviewed=3),"exact standalone counts")

def test_tsi22_negative_controls(data):
    cases=[
        ("wrong blob",lambda p:p["dependency_closure"].update({CX:"0"*40})),
        ("old profile",lambda p:p.update(service_version="2.1")),
        ("candidate authority",lambda p:p.update(xsd_authority="candidate")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][1].update(operation=NAMES[0])),
        ("invented Get root",lambda p:p["operations"][0].update(request_schema_ref={"root":S+".GetTrainSetCompositionRequest"})),
        ("type only legacy",lambda p:p["operations"][1]["request_schema_ref"].update(root=None,declaration_scope="common_type_only")),
        ("qualified lifecycle root",lambda p:p["operations"][1]["request_schema_ref"].update(root=S+".SubscribeTrainSetCompositionRequest")),
        ("wrong unsubscribe root",lambda p:p["operations"][2]["immediate_response_schema_ref"].update(root="SubscribeResponse")),
        ("Reply-Path alias",lambda p:p["operations"][1]["request_members"][2].update(name="Reply-Path")),
        ("optional client",lambda p:p["operations"][1]["request_members"][0].update(min_occurs="0")),
        ("flat response",lambda p:p["operations"][0].update(response_members=p["tsi_semantic_review"]["coach_fields"])),
        ("single coach maximum",lambda p:p["operations"][0]["response_members"][0].update(max_occurs="1")),
        ("mandatory CoupledSide",lambda p:p["tsi_semantic_review"]["coach_fields"][5].update(min_occurs="1")),
        ("TSI001 wrongly affected",lambda p:p["tsi_semantic_review"].update(historical_tsi001_affected=True)),
        ("invented Get error",lambda p:p["operations"][0]["response_context"].update(operation_error_path="OperationErrorMessage/ErrorCode")),
        ("Get POST",lambda p:p["operations"][0].update(transport_method="POST")),
        ("wrong source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("invented table",lambda p:p["operations"][0]["inventory_locator"].update(table="Table 1")),
        ("mandatory Get",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional Subscribe",lambda p:p["operations"][1].update(obligation="OPTIONAL")),
        ("automatic query",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("passive subscribe",lambda p:p["operations"][1].update(probe_policy="passive_only")),
        ("legacy choice",lambda p:p["operations"][1]["response_context"].update(compositor="choice")),
        ("missing heartbeat member",lambda p:p["operations"][1]["response_members"].pop(1)),
        ("optional Unsubscribe Active",lambda p:p["operations"][2]["response_members"][0].update(min_occurs="0")),
        ("HTTP receipt",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("XML receipt",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("invented payload",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"root":"DataAcceptedResponse"})),
        ("fixed heartbeat",lambda p:p["tsi_semantic_review"]["heartbeat_context"].update(fixed_cadence_inferred=True)),
        ("unestablished heartbeat",lambda p:p["tsi_semantic_review"]["heartbeat_context"].update(requires_established_subscription=False)),
        ("universal unsupported",lambda p:p["operations"][1]["response_context"].update(universal_unsupported_encoding_established=True)),
        ("unsupported verdict",lambda p:p["tsi_semantic_review"]["unsupported_report_context"].update(standalone_capability_verdict=True)),
        ("Get requires both",lambda p:p["tsi_semantic_review"]["ordinary_family_rule"].update(get_requires_all=list(NAMES[1:]))),
        ("unconditional family",lambda p:p["normative_scope_review"].update(group_applicability="MANDATORY")),
        ("trainset network",lambda p:p["normative_scope_review"].update(publication_network="trainset_ip_network")),
        ("coach suffix",lambda p:p["normative_scope_review"]["discovery_publication"].update(trainset_coach_suffix_required=True)),
        ("waive multilingual conflict",lambda p:p["normative_scope_review"]["discovery_publication"].update(multilingual_uniform_requirement_inferred=True)),
        ("old cited Common substitute",lambda p:p["tsi_semantic_review"].update(common_publication_is_executable_substitute=True)),
        ("runtime activation",lambda p:p["tsi_semantic_review"].update(supplemental_runtime_consumption=True)),
        ("omit shared finding",lambda p:p["tsi_semantic_review"]["supplemental_findings"].remove("TSD-006")),
        ("enum globals as operations",lambda p:p["tsi_semantic_review"].update(closure_global_count=3)),
    ]
    require(len(cases)==42,"fixed negative inventory")
    for name,mutate in cases:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try:
            verify_tsi22(trial)
        except (ValueError,ValidationError):
            print("OK TSI V2.2 manifest rejection:",name)
        else:
            raise ValueError("negative accepted "+name)
    return len(cases)

def test_tsi22_xml():
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX)))
    checks=[]
    def node(root,body):
        return etree.fromstring(f"<{root}>{body}</{root}>".encode())
    def check(root,body,expected,label):
        actual=schema.validate(node(root,body))
        require(actual==expected,label+": "+str(schema.error_log.last_error))
        checks.append(expected)
        print("OK TSI V2.2 XML",label,"valid" if expected else "invalid")
    coach="<CoachNumber><Value>1</Value></CoachNumber><FrontCabin><Value>A</Value></FrontCabin><RearCabin><Value>B</Value></RearCabin><CoachPositionInTrainSet><Value>1</Value></CoachPositionInTrainSet><CoachState>Master</CoachState>"
    def wrap(body):
        return "<SingleCoach>"+body+"</SingleCoach>"
    for label,body,expected in [
        ("one coach",wrap(coach),True),("two coaches",wrap(coach)*2,True),("empty composition","",False),
        ("flat legacy",coach,False),("empty coach",wrap(""),False),
        ("optional type",wrap("<CoachType><Value>EMU</Value></CoachType>"+coach),True),
        ("missing CoachState",wrap(coach.replace("<CoachState>Master</CoachState>","")),False),
        ("invalid state",wrap(coach.replace("Master","master")),False),
        ("position annotation not constraint",wrap(coach.replace("<Value>1</Value>","<Value>0</Value>")),True),
        ("cabin annotation not enum",wrap(coach.replace("<Value>A</Value>","<Value>Cabin-X</Value>")),True),
        ("missing CoachNumber",wrap(coach.replace("<CoachNumber><Value>1</Value></CoachNumber>","")),False),
        ("duplicate state",wrap(coach+"<CoachState>Master</CoachState>"),False),
        ("error branch","<OperationErrorMessage><Value>error</Value></OperationErrorMessage>",False),
        ("wrong order",wrap(coach.replace("<FrontCabin><Value>A</Value></FrontCabin><RearCabin><Value>B</Value></RearCabin>","<RearCabin><Value>B</Value></RearCabin><FrontCabin><Value>A</Value></FrontCabin>")),False)
    ]:
        check(R,body,expected,label)
    for value in COUPLED+["invalid",""]:
        check(R,wrap(coach.replace("<CoachState>",f"<CoupledSide>{value}</CoupledSide><CoachState>")),value in COUPLED,"CoupledSide "+repr(value))
    check(R,wrap(coach.replace("<CoachState>","<CoupledSide>A</CoupledSide><CoupledSide>B</CoupledSide><CoachState>")),False,"duplicate CoupledSide")
    check(S+".GetTrainSetCompositionRequest","",False,"absent Get request")
    ip="<Client-IP-Address><Value>192.0.2.1</Value></Client-IP-Address>"
    opts="<ReplyPort><Value>8080</Value></ReplyPort><ReplyPath><Value>/callback</Value></ReplyPath>"
    active="<Active><Value>true</Value></Active>"
    error="<OperationErrorMessage><Value>unsupported</Value><ErrorCode>OperationNotSupported</ErrorCode></OperationErrorMessage>"
    hb="<Heartbeat><Value>PT10S</Value></Heartbeat>"
    for v in ("Subscribe","Unsubscribe"):
        for label,body,expected in [
            ("minimal",ip,True),("callback fields",ip+opts,True),("missing IP",opts,False),
            ("Reply-Path spelling",ip+opts.replace("ReplyPath","Reply-Path"),False),
            ("extra coach parameter",ip+"<CoachNumber><Value>1</Value></CoachNumber>",False),
            ("order",opts+ip,False),("duplicate address",ip*2,False)
        ]:
            check(v+"Request",body,expected,v+" request "+label)
        for label,body,expected in [
            ("active",active,True),("error only",error,v=="Subscribe"),
            ("both",active+error,True),("empty","",v=="Subscribe"),
            ("heartbeat",active+hb,v=="Subscribe"),("wrong order",error+active,False),
            ("missing error Value",active+"<OperationErrorMessage><ErrorCode>OperationNotSupported</ErrorCode></OperationErrorMessage>",False),
            ("unknown enum",active+error.replace("OperationNotSupported","BadCode"),False)
        ]:
            check(v+"Response",body,expected,v+" ACK "+label)
        check(S+"."+v+"TrainSetCompositionRequest",ip,False,"invented qualified request "+v)
        check(S+"."+v+"TrainSetCompositionResponse",active,False,"invented qualified response "+v)
    for label,body,expected in [
        ("zero",hb.replace("PT10S","PT0S"),True),("duration only",hb,True),
        ("raw duration","<Heartbeat>PT10S</Heartbeat>",False),
        ("invalid duration",hb.replace("PT10S","10"),False),
        ("missing duration Value","<Heartbeat><ErrorCode>DataNotValid</ErrorCode></Heartbeat>",False),
        ("duplicate duration",hb*2,False),("all ACK fields",active+hb+error,True)
    ]:
        check("SubscribeResponse",body,expected,"heartbeat "+label)
    check("DataAcceptedResponse",error,True,"generic receipt independent root")
    check("DataAcceptedResponse",active,False,"immediate ACK is not receipt")
    check("DataAcceptedResponse","",False,"empty receipt choice")
    check("RailSubmode","unknown",True,"Enum global is not service operation")
    require(len(checks)==67,"fixed XML fixture inventory")
    return sum(checks),len(checks)-sum(checks)

def test_tsi22_report_scope():
    # Audit-only evidence discriminator, not a production matcher or compliance verdict.
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX)))
    direct="<OperationErrorMessage><Value>unsupported</Value><ErrorCode>OperationNotSupported</ErrorCode></OperationErrorMessage>"
    active="<Active><Value>true</Value></Active>"
    def report(root,body,expected_root,correlated):
        node=etree.fromstring(f"<{root}>{body}</{root}>".encode())
        return (correlated is True and expected_root in ("SubscribeResponse","UnsubscribeResponse") and root==expected_root and schema.validate(node) and node.findtext("OperationErrorMessage/ErrorCode")=="OperationNotSupported")
    cases=[
        ("direct subscribe","SubscribeResponse",direct,"SubscribeResponse",True,True),
        ("direct unsubscribe","UnsubscribeResponse",active+direct,"UnsubscribeResponse",True,True),
        ("missing Active","UnsubscribeResponse",direct,"UnsubscribeResponse",True,False),
        ("uncorrelated","SubscribeResponse",direct,"SubscribeResponse",False,False),
        ("unknown correlation","SubscribeResponse",direct,"SubscribeResponse",None,False),
        ("wrong operation","SubscribeResponse",direct,"UnsubscribeResponse",True,False),
        ("receipt","DataAcceptedResponse",direct,"SubscribeResponse",True,False),
        ("field-specific","SubscribeResponse","<Active><Value>false</Value><ErrorCode>OperationNotSupported</ErrorCode></Active>","SubscribeResponse",True,False),
        ("free text","SubscribeResponse","<OperationErrorMessage><Value>OperationNotSupported</Value></OperationErrorMessage>","SubscribeResponse",True,False),
        ("false Active","SubscribeResponse",active.replace("true","false"),"SubscribeResponse",True,False),
        ("missing Value","SubscribeResponse","<OperationErrorMessage><ErrorCode>OperationNotSupported</ErrorCode></OperationErrorMessage>","SubscribeResponse",True,False),
    ]
    for label,root,body,expected_root,correlated,expected in cases:
        require(report(root,body,expected_root,correlated)==expected,"report scope "+label)
        print("OK TSI V2.2 report scope",label)
    return len(cases)

if __name__=="__main__":
    data=load(TSI22)
    verify_tsi22(data)
    n=test_tsi22_negative_controls(data)
    v,i=test_tsi22_xml()
    c=test_tsi22_report_scope()
    print(f"PASSED TSI V2.2 standalone: 3 reviewed unresolved operations, {n} negative controls, {v} valid/{i} invalid XML controls, {c} report scope controls; zero probes")
