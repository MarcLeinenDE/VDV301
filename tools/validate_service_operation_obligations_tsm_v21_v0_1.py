#!/usr/bin/env python3
"""Independent offline TSM V2.1 historical XML and scoped-duty audit."""
from pathlib import Path
from itertools import product
import copy
import hashlib
import json
import shutil
import tempfile
import xml.etree.ElementTree as ET
from lxml import etree
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from validate_service_operation_obligations_v0_1 import condition_truth

ROOT = Path(__file__).resolve().parents[1]
TSM21 = "sdk_manifest/service_operation_obligations_tsm_v21_v0.1.json"
TSM21_SCHEMA = "sdk_manifest/service_operation_obligations_tsm_v21_v0.1.schema.json"
TSM21_VALIDATOR = "tools/validate_service_operation_obligations_tsm_v21_v0_1.py"
S, PID = "TrainSetManagementService", "xsd:TrainSetManagementService@2.1:official"
SX, IX, CX, EX = "IBIS-IP_TrainSetManagementService_V2.1.xsd", "IBIS-IP_TrainSetInformationService_V2.1.xsd", "IBIS-IP_common_V2.0.xsd", "IBIS-IP_Enumerations_V2.0.xsd"
BLOBS = {"IBIS-IP_TrainSetManagementService_V2.1.xsd":"add9d1cb37e5759ff7a77855b239108d38373206","IBIS-IP_TrainSetInformationService_V2.1.xsd":"897f373e31b76aa23d8bc206854b042524e4c102","IBIS-IP_common_V2.0.xsd":"8608e3dcd665c197c34da7f6ec6af5a3758da164","IBIS-IP_Enumerations_V2.0.xsd":"27e3c183b00381d959622d13c10543123af8eef6"}
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
NAMES = ["SetSlaveMode","SetNeutralMode","GetTrainSetComposition","SubscribeTrainSetComposition","UnsubscribeTrainSetComposition"]
PAIRS = [["TrainSetManagementService.SetSlaveModeRequest","TrainSetManagementService.SetSlaveModeRequestStructure"],["TrainSetManagementService.SetSlaveModeResponse","DataAcceptedResponseStructure"],["TrainSetManagementService.SetNeutralModeRequest","TrainSetManagementService.SetNeutralModeRequestStructure"],["TrainSetManagementService.SetNeutralModeResponse","DataAcceptedResponseStructure"],["TrainSetManagementService.GetTrainSetComposition","TrainSetInformationService.GetTrainSetCompositionResponseStructure"]]
ERRORS = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]
FACTS = [["same_provider.same_profile.participating_trainset_obu_confirmed","applicable_tsm_v21_publication_confirmed","same_deployment.tsm_role_transition_procedure_selected","same_provider.same_profile.slave_assignment_target_role_confirmed"],["same_provider.same_profile.participating_trainset_obu_confirmed","applicable_tsm_v21_publication_confirmed","same_deployment.tsm_role_transition_procedure_selected","same_provider.same_profile.slave_to_neutral_target_role_confirmed"],["same_provider.same_profile.participating_trainset_obu_confirmed","applicable_tsm_v21_publication_confirmed"]]
SOURCE_IDS = {"TRAINSET_V2.1","VDV301-2_BASE_V2.0","COMMON_V1.0","COMMON_V2.0"}


def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))


def require(ok, label):
    if not ok:
        raise ValueError(label)


def blob(path):
    raw = (ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()


def pairs(node):
    return [[e.get("name"),e.get("type")] for e in node.findall("xs:element",NS)]


def members(node, typ, compositor):
    g = node.find(f"xs:complexType[@name='{typ}']/xs:{compositor}",NS)
    require(g is not None,"missing compositor "+typ)
    return [dict(name=e.get("name"),type=e.get("type"),min_occurs=e.get("minOccurs","1"),
                 max_occurs=e.get("maxOccurs","1")) for e in g.findall("xs:element",NS)]


def includes(node):
    return {e.get("schemaLocation") for e in node.findall("xs:include",NS)}


def enumeration(node, typ):
    return [e.get("value") for e in node.findall(f"xs:simpleType[@name='{typ}']/xs:restriction/xs:enumeration",NS)]


def condition(facts):
    return {"all":[{"fact":f,"equals":True} for f in facts]}


def verify_tsm21(data):
    schema=load(TSM21_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require(p["profile_id"]==PID and p["dependency_closure"]==BLOBS
            and all(blob(f)==b for f,b in BLOBS.items()),"exact closure identity")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official closure")
    x,i,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,IX,CX,EX))
    require(includes(x)=={IX,CX,EX} and includes(i)=={CX} and includes(c)=={EX} and not includes(e),"include closure")
    g=x.find("xs:group[@name='TrainSetManagementServiceOperations']/xs:sequence",NS)
    require(g is not None and pairs(g)==pairs(x)==PAIRS,"five exact global/local pairs")
    require(pairs(i)==[["TrainSetInformationService.GetTrainSetCompositionResponse",PAIRS[4][1]]]
            and not pairs(c) and not pairs(e),"six closure globals")
    sem=p["tsm_semantic_review"]
    require(sem["selected_service_global_pairs"]==sem["selected_service_group_pairs"]==PAIRS
            and sem["closure_global_count"]==6 and sem["common_global_count"]==sem["enum_global_count"]==0,"root inventory")
    require(enumeration(e,"ErrorCodeEnumeration")==ERRORS==sem["selected_error_codes"]
            and enumeration(i,"CoachStateEnumeration")==["Master","Slave","Neutral","Unknown"]
            and enumeration(i,"CoupledSideEnumeration")==["None","A","B","A+B"],"historical enums")
    require(members(i,PAIRS[4][1],"sequence")==sem["coach_fields"],"flat shared type")
    require([(a["name"],a["min_occurs"],a["max_occurs"]) for a in sem["coach_fields"]]
            ==[("CoachType","0","1"),("CoachNumber","1","1"),("FrontCabin","1","1"),("RearCabin","1","1"),
               ("CoachPositionInTrainSet","1","1"),("CoupledSide","0","1"),("CoachState","1","1")],"flat cardinalities")
    ack=members(c,"DataAcceptedResponseStructure","choice")
    require(ack==sem["command_ack_members"] and members(c,"DataAcceptedResponseDataStructure","sequence")
            ==sem["command_ack_data_members"],"command ACK")
    require(members(x,PAIRS[2][1],"sequence")==[],"empty neutral structural request")
    require(p["service_presence"]["condition"]==condition(FACTS[2]) and p["service_presence"]["obligation"]=="CONDITIONAL"
            and p["service_presence"]["minimum_instances"]==1,"scoped service requirement")
    scope=p["normative_scope_review"]
    require(scope["publication_network"]=="trainset_ip_network" and scope["discovery_publication"]["trainset_coach_suffix_required"]
            and scope["group_applicability"]=="UNRESOLVED" and scope["condition_evidence_must_be_independent"]
            and not scope["false_or_unknown_condition_fault_allowed"],"separate provider/family scope")
    pins={z["source_id"]:z["expected_sha256"] for z in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_locs(value):
        if isinstance(value,dict):
            if {"source_id","sha256","printed_pages","section","table"}<=set(value):
                require(value["source_id"] in SOURCE_IDS and value["sha256"]==pins[value["source_id"]]
                        and value["printed_pages"] and all(type(n) is int and n>0 for n in value["printed_pages"]),"source pin")
            else:
                for v in value.values(): check_locs(v)
        elif isinstance(value,list):
            for v in value: check_locs(v)
    check_locs(p)
    ops=p["operations"]
    require([o["operation"] for o in ops]==NAMES,"five operations")
    for n,o in enumerate(ops):
        duty="CONDITIONAL" if n<3 else "UNRESOLVED"
        require(o["obligation"]==duty and o["condition"]==(condition(FACTS[n]) if n<3 else None),"scoped duty")
        require(o["review_state"]==("obligation_verified" if n<3 else "obligation_reviewed_unresolved")
                and o["normative_review"]["independent_baseline"]==duty
                and not o["normative_review"]["condition_false_or_unknown_fault_allowed"]
                and not o["normative_review"]["client_invocation_duty_established"],"no inferred invocation/fault")
        require(o["transport_method"]==["POST","GET","GET","POST","POST"][n]
                and o["invocation_effect"]==["role_state_change","role_state_change","read_only","subscription_create","subscription_remove"][n]
                and o["probe_policy"]==("passive_only" if n==2 else "explicit_opt_in_required")
                and o["automatic_probe_allowed"] is False,"effect-based safety")
        require(o["unsupported_response"] is None and not o["response_context"]["operation_not_supported_enum_allowed"]
                and not o["response_context"]["universal_unsupported_encoding_established"],"no invented unsupported encoding")
        require(o["inventory_locator"]["printed_pages"]==[28] and o["inventory_locator"]["table"] is None
                and o["inventory_locator"] in o["obligation_evidence"] and o["detail_locator"] in o["obligation_evidence"],"inventory/body")
        require(o["normative_review"]["group_application"]==("not_subscription_family_member" if n<2 else "conditional_shared_model_only"),"family partition")
        if n<2:
            require(o["immediate_response_schema_ref"]["root"]==PAIRS[2*n+1][0]
                    and o["immediate_response_schema_ref"]["type"]==PAIRS[2*n+1][1] and o["response_members"]==ack
                    and o["response_context"]["data_accepted_error_path"]=="DataAcceptedResponseData/ErrorCode","command ACK")
            require(o["xsd_structure"]["service_global_elements"]==[z[0] for z in PAIRS[2*n:2*n+2]]
                    and o["request_members"]==members(x,PAIRS[2*n][1],"sequence"),"command structures")
            if n==0:
                require(o["request_schema_ref"]["root"]==PAIRS[0][0] and o["structural_request_schema_ref"] is None,"slave request")
            else:
                require(o["documented_request_type"] is None and o["request_schema_ref"] is None
                        and o["structural_request_schema_ref"]["root"]==PAIRS[2][0]
                        and sem["neutral_no_data_documented"] and sem["neutral_empty_root_not_wire_body"],"neutral body boundary")
        elif n==2:
            require(o["request_schema_ref"] is None and o["immediate_response_schema_ref"]["root"]==PAIRS[4][0]
                    and o["immediate_response_schema_ref"]["type"]==PAIRS[4][1] and o["response_members"]==sem["coach_fields"],"historical response")
        else:
            verb="Subscribe" if n==3 else "Unsubscribe"
            for key,typ in (("request_schema_ref",verb+"RequestStructure"),("immediate_response_schema_ref",verb+"ResponseStructure")):
                require(o[key]==dict(filename=CX,root=None,type=typ,declaration_scope="common_type_only"),"type-only lifecycle")
            require(o["request_members"]==members(c,verb+"RequestStructure","sequence")
                    and o["response_members"]==members(c,verb+"ResponseStructure","choice")
                    and not o["xsd_structure"]["service_global_elements"],"generic type context")
        cb=o["callback_context"]
        if n==3:
            require(cb["change_notification_documented"] and cb["payload_schema_ref"] is None
                    and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED"
                    and cb["heartbeat_member_in_immediate_response"] is False,"no invented receipt")
        else:
            require(cb is None,"callback scope")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=5,obligations_terminal=3,
            obligations_unresolved=2,automatic_probes_allowed=0,obligations_reviewed=5),"exact counts")


# Test-only evidence filter; never an operational verdict or command interface.
SCOPE_FIELDS=("deployment","provider","profile","service","family","role","publication")


def fixture_context(records,target,facts):
    if target.get("publication")!="TRAINSET_V2.1":
        return {}
    values={}
    for fact in facts:
        observed={r["value"] for r in records if r.get("fact")==fact
                  and all(r.get(k)==target[k] for k in SCOPE_FIELDS) and r.get("origin")=="independent"
                  and isinstance(r.get("evidence_id"),str) and r["evidence_id"].strip() and type(r.get("value")) is bool}
        if len(observed)==1: values[fact]=next(iter(observed))
    return values


def test_tsm21_conditions(data):
    count=0
    for n,facts in enumerate(FACTS):
        row=data["profiles"][0]["operations"][n]
        target=dict(deployment="fixture",provider="provider",profile=PID,service=S,family=row["data_family"],
                    role=["slave_assignment_target","slave_to_neutral_target","participating_obu"][n],publication="TRAINSET_V2.1")
        def record(f,v):
            return dict(target,fact=f,value=v,origin="independent",evidence_id="fixture:"+f)
        def evaluate(records,expected):
            nonlocal count
            require(condition_truth(row["condition"],fixture_context(records,target,facts)) is expected,"scoped condition")
            count+=1
        for combination in product((None,False,True),repeat=len(facts)):
            expected=False if False in combination else None if None in combination else True
            evaluate([record(f,v) for f,v in zip(facts,combination) if v is not None],expected)
            evaluate([record(f,v) for f,v in zip(facts,combination)],expected)
        complete=[record(f,True) for f in facts]
        for j,f in enumerate(facts):
            for invalid in (0,1,"true","false",None,[],{}):
                trial=copy.deepcopy(complete);trial[j]["value"]=invalid;evaluate(trial,None)
            for key in SCOPE_FIELDS:
                trial=copy.deepcopy(complete);trial[j][key]="wrong";evaluate(trial,None)
            for origin in ("schema","inventory","discovery","observed_support","normative_duty","inferred"):
                trial=copy.deepcopy(complete);trial[j]["origin"]=origin;evaluate(trial,None)
            evaluate(complete+[record(f,False)],None)
            trial=copy.deepcopy(complete);trial[j].pop("evidence_id");evaluate(trial,None)
        for name in NAMES:
            evaluate([record("same_provider.same_profile.confirmed_support."+name,True)],None)
        evaluate([record("discovered_tsm",True)],None)
    require(count==580,"fixed condition inventory")
    return count


def test_tsm21_negative_controls(data):
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({IX:"0"*40})),
        ("wrong authority",lambda p:p.update(xsd_authority="candidate")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][1].update(operation=NAMES[0])),
        ("neutral POST",lambda p:p["operations"][1].update(transport_method="POST")),
        ("neutral read-only",lambda p:p["operations"][1].update(invocation_effect="read_only")),
        ("neutral automatic",lambda p:p["operations"][1].update(automatic_probe_allowed=True)),
        ("neutral passive",lambda p:p["operations"][1].update(probe_policy="passive_only")),
        ("empty wire body",lambda p:p["operations"][1].update(request_schema_ref=p["operations"][1]["structural_request_schema_ref"])),
        ("lost neutral declaration",lambda p:p["operations"][1].update(structural_request_schema_ref=None)),
        ("unconditional Get",lambda p:p["operations"][2].update(obligation="MANDATORY")),
        ("unconditional command",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("missing role condition",lambda p:p["operations"][0]["condition"]["all"].pop()),
        ("self support condition",lambda p:p["operations"][0]["condition"]["all"][0].update(fact="same_provider.same_profile.confirmed_support.SetSlaveMode")),
        ("other provider role",lambda p:p["operations"][1]["condition"]["all"][0].update(fact="other_provider.participating_trainset_obu")),
        ("corrected Get root",lambda p:p["operations"][2]["immediate_response_schema_ref"].update(root=PAIRS[4][0]+"Response")),
        ("TSI root alias",lambda p:p["operations"][2]["immediate_response_schema_ref"].update(root="TrainSetInformationService.GetTrainSetCompositionResponse")),
        ("mandatory CoupledSide",lambda p:p["operations"][2]["response_members"][5].update(min_occurs="1")),
        ("invented lifecycle root",lambda p:p["operations"][3]["request_schema_ref"].update(root="SubscribeRequest")),
        ("lifecycle command ACK",lambda p:p["operations"][3]["immediate_response_schema_ref"].update(type="DataAcceptedResponseStructure")),
        ("callback receipt",lambda p:p["operations"][3]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback QName",lambda p:p["operations"][3]["callback_context"].update(payload_schema_ref={"root":PAIRS[4][0]})),
        ("heartbeat",lambda p:p["operations"][3]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("mandatory subscription",lambda p:p["operations"][3].update(obligation="MANDATORY")),
        ("optional termination",lambda p:p["operations"][4].update(obligation="OPTIONAL")),
        ("wrong family",lambda p:p["operations"][0].update(data_family="TrainSetComposition")),
        ("command accepted code lost",lambda p:p["operations"][0]["response_context"].update(data_accepted_error_path=None)),
        ("unsupported enum",lambda p:p["operations"][0]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("unsupported verdict",lambda p:p["operations"][0].update(unsupported_response={"status":404})),
        ("unconditional service presence",lambda p:p["service_presence"].update(obligation="MANDATORY")),
        ("wrong network",lambda p:p["normative_scope_review"].update(publication_network="coach_ip_network")),
        ("omitted suffix",lambda p:p["normative_scope_review"]["discovery_publication"].update(trainset_coach_suffix_required=False)),
        ("inferred group applicability",lambda p:p["normative_scope_review"].update(group_applicability="MANDATORY")),
        ("wrong source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("invented table",lambda p:p["operations"][0]["inventory_locator"].update(table="Table 1")),
        ("lost shared identity",lambda p:p["tsm_semantic_review"]["supplemental_findings"].remove("TSD-006")),
        ("runtime activation",lambda p:p["tsm_semantic_review"].update(supplemental_runtime_consumption=True)),
    ]
    for label,mutate in controls:
        trial=copy.deepcopy(data);mutate(trial["profiles"][0])
        try: verify_tsm21(trial)
        except (ValueError,ValidationError): print("OK TSM V2.1 negative control rejected:",label)
        else: raise ValueError("accepted manifest mutation "+label)
    return len(controls)


def test_tsm21_xml():
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX)))
    checks=[]
    def check(selected,root,body,expected,label):
        node=etree.fromstring(f"<{root}>{body}</{root}>".encode())
        require(selected.validate(node)==expected,label+": "+str(selected.error_log.last_error))
        checks.append(expected)
        print("OK TSM V2.1 XML",label,"expected","valid" if expected else "invalid")
    coach="<CoachNumberOfMaster><Value>1</Value></CoachNumberOfMaster>"
    err="<OperationErrorMessage><Value>error</Value><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>"
    accepted=("<DataAcceptedResponseData><TimeStamp><Value>2026-01-01T00:00:00Z</Value></TimeStamp>"
              "<DataAccepted><Value>true</Value></DataAccepted></DataAcceptedResponseData>")
    for label,body,expected in [("master number",coach,True),("missing number","",False),
            ("missing Value","<CoachNumberOfMaster/>",False),("duplicate number",coach*2,False)]:
        check(schema,PAIRS[0][0],body,expected,label)
    check(schema,PAIRS[2][0],"",True,"empty structural request only")
    check(schema,PAIRS[2][0],coach,False,"neutral parameters rejected")
    for n in (1,3):
        for label,body,expected in [("accepted",accepted,True),("error choice",err,True),
                ("both branches",accepted+err,False),("empty ACK","",False),
                ("missing Timestamp",accepted.replace("<TimeStamp><Value>2026-01-01T00:00:00Z</Value></TimeStamp>",""),False),
                ("nested historical error",accepted.replace("</DataAcceptedResponseData>","<ErrorCode>DataNotValid</ErrorCode></DataAcceptedResponseData>"),True),
                ("nested unsupported enum",accepted.replace("</DataAcceptedResponseData>","<ErrorCode>OperationNotSupported</ErrorCode></DataAcceptedResponseData>"),False),
                ("direct unsupported enum",err.replace("DataNotValid","OperationNotSupported"),False),
                ("missing error Value","<OperationErrorMessage><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>",False),
                ("lifecycle Active","<Active><Value>true</Value></Active>",False)]:
            check(schema,PAIRS[n][0],body,expected,PAIRS[n][0]+" "+label)
    flat=("<CoachNumber><Value>1</Value></CoachNumber><FrontCabin><Value>A</Value></FrontCabin>"
          "<RearCabin><Value>B</Value></RearCabin><CoachPositionInTrainSet><Value>1</Value></CoachPositionInTrainSet>"
          "<CoupledSide>A</CoupledSide><CoachState>Master</CoachState>")
    for label,body,expected in [("flat coach",flat,True),("omit optional CoupledSide",flat.replace("<CoupledSide>A</CoupledSide>",""),True),
            ("explicit None",flat.replace("<CoupledSide>A</CoupledSide>","<CoupledSide>None</CoupledSide>"),True),
            ("invalid coupled side",flat.replace("<CoupledSide>A</CoupledSide>","<CoupledSide>X</CoupledSide>"),False),
            ("two flat coaches",flat*2,False),("later wrapper","<SingleCoach>"+flat+"</SingleCoach>",False),("error-only",err,False)]:
        check(schema,PAIRS[4][0],body,expected,label)
    check(schema,PAIRS[4][0]+"Response",flat,False,"corrected root absent")
    check(schema,"TrainSetInformationService.GetTrainSetCompositionResponse",flat,True,"dependency root structurally valid but not TSM binding")
    check(schema,PAIRS[4][0]+"Request","",False,"Get request absent")
    ip="<Client-IP-Address><Value>192.0.2.2</Value></Client-IP-Address>"
    active="<Active><Value>true</Value></Active>"
    with tempfile.TemporaryDirectory(prefix="tsm21_") as folder:
        folder=Path(folder)
        for filename in BLOBS: shutil.copyfile(ROOT/filename,folder/filename)
        test_xsd=folder/"test_types.xsd"
        roots="".join(f'<xs:element name="Test{v}{k}" type="{v}{k}Structure"/>' for v in ("Subscribe","Unsubscribe") for k in ("Request","Response"))
        test_xsd.write_text('<xs:schema xmlns:xs="'+NS["xs"]+'"><xs:include schemaLocation="'+SX+'"/>'+roots+'</xs:schema>',encoding="utf-8")
        typed=etree.XMLSchema(etree.parse(str(test_xsd)))
        for v in ("Subscribe","Unsubscribe"):
            for name,body in [(v+"Request",ip),(v+"Response",active),(S+"."+v+"TrainSetCompositionRequest",ip),(S+"."+v+"TrainSetCompositionResponse",active)]:
                check(schema,name,body,False,"absent wire root "+name)
            for label,body,expected in [("IP",ip,True),("ReplyPath",ip+"<ReplyPath><Value>/callback</Value></ReplyPath>",True),
                    ("missing IP","",False),("Reply-Path alias",ip+"<Reply-Path><Value>/callback</Value></Reply-Path>",False)]:
                check(typed,"Test"+v+"Request",body,expected,v+" type-only "+label)
            for label,body,expected in [("Active",active,True),("error",err,True),("both",active+err,False),
                    ("empty","",False),("heartbeat",active+"<Heartbeat>PT10S</Heartbeat>",False),
                    ("unsupported enum",err.replace("DataNotValid","OperationNotSupported"),False)]:
                check(typed,"Test"+v+"Response",body,expected,v+" type-only ACK "+label)
    check(schema,"DataAcceptedResponse",accepted,False,"generic ACK type is not a global receipt")
    require(len(checks)==65,"fixed XML inventory")
    return sum(checks),len(checks)-sum(checks)


if __name__=="__main__":
    data=load(TSM21)
    verify_tsm21(data)
    negatives=test_tsm21_negative_controls(data)
    valid,invalid=test_tsm21_xml()
    fixtures=test_tsm21_conditions(data)
    print(f"PASSED TSM V2.1 standalone: 5 reviewed operations, 3 conditional/2 unresolved; {negatives} negative controls; {valid} valid/{invalid} invalid XML controls; {fixtures} scoped condition fixtures; zero probes")
