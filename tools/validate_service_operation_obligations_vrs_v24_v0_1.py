#!/usr/bin/env python3
"""Independent VRS V2.4 candidate synthetic controls; no device/network probes."""
from pathlib import Path
import copy
import hashlib
import json
import shutil
import tempfile
from lxml import etree
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "sdk_manifest/service_operation_obligations_vrs_v24_v0.1.json"
SCHEMA = ROOT / "sdk_manifest/service_operation_obligations_vrs_v24_v0.1.schema.json"
S = "VideoRecordingService"
SX = "IBIS-IP_VideoRecordingService_V2.4.xsd"
C = "IBIS-IP_common_V2.0.xsd"
E = "IBIS-IP_Enumerations_V2.0.xsd"
BLOBS = {SX: "07ff2c41731e63fd85b203e4b8e0186136caaaaf", C: "8608e3dcd665c197c34da7f6ec6af5a3758da164", E: "27e3c183b00381d959622d13c10543123af8eef6"}
NAMES = ["StartRecordingRRM","StartRecordingERM","PauseRecordingRRM","StopRecording","ForceStopRecording","GetVideoRecordingState","SubscribeVideoRecordingState","UnsubscribeVideoRecordingState"]
STATES = ["RRM","ERM","RRMFUT","ERMFUT","OFF","PAUSE"]
MODES = ["IBIS-IP","CVCU"]
ERRORS = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]
RESP = S + ".VideoRecordingStateResponseStructure"
PAUSE = S + ".PauseRecordingRRMRequestStruture"
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
# The outer choice and inner sequence are independent; flattening would
# silently reproduce the historical official V2.0 model.
RESPONSE = [("VideoRecordingState","VideoRecordingStateStructure","1","1"),
            ("OperationErrorMessage","IBIS-IP.string","1","1")]
STATE_MEMBERS = [("State","VideoRecordingStateEnumeration","1","1"),
                 ("AlarmArchiveFillLevel","IBIS-IP.int","0","1"),
                 ("StartStopMode","RecordingSystemStartStopModeEnumeration","0","1")]
PAUSE_MEMBERS = [("PauseInterval","IBIS-IP.int","1","1")]
REQUEST = [("Client-IP-Address","IBIS-IP.string","1","1"),
           ("ReplyPort","IBIS-IP.int","0","1"),("ReplyPath","IBIS-IP.string","0","1")]
LIFECYCLE = [("Active","IBIS-IP.boolean","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")]

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def require(ok, label):
    if not ok:
        raise ValueError(label)

def blob(path):
    b = path.read_bytes()
    return hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()

def parsed(path):
    return etree.parse(str(path), etree.XMLParser(resolve_entities=False,no_network=True))

def model(node, compositor, expected):
    require(node is not None, "missing type")
    m = node.find("xs:"+compositor,NS)
    require(m is not None and m.get("minOccurs","1")==m.get("maxOccurs","1")=="1", "exact compositor")
    require(len(m)==len(expected), "exact model child count")
    require(all(etree.QName(e).localname=="element" for e in m), "only element children")
    actual=[(e.get("name"),e.get("type"),e.get("minOccurs","1"),e.get("maxOccurs","1")) for e in m]
    require(actual==expected, "exact model members")
    return actual

def tuples(members):
    return [(x["name"],x["type"],x["min_occurs"],x["max_occurs"]) for x in members]

def verify_vrs24(data):
    Draft202012Validator(load(SCHEMA)).validate(data)
    p=data["profiles"][0]; sem=p["vrs_semantic_review"]; ops=p["operations"]
    require(p["profile_id"]=="xsd:VideoRecordingService@2.4:candidate" and p["dependency_closure"]==BLOBS,"candidate profile")
    for filename,sha in BLOBS.items():
        require(blob(ROOT/filename)==sha,"blob mismatch "+filename)
    service,common,enums=(parsed(ROOT/n).getroot() for n in (SX,C,E))
    pairs=[]
    for i,n in enumerate(NAMES[:6]):
        if i==2: pairs.append((S+".PauseRecordingRRMRequest",PAUSE))
        pairs.append((S+"."+n+"Response",RESP))
    actual=[(e.get("name"),e.get("type")) for e in service.findall("xs:element",NS)]
    group=[(e.get("name"),e.get("type")) for e in service.findall("xs:group/xs:sequence/xs:element",NS)]
    require(actual==group==pairs,"exact seven global/group declarations")
    require(sem["selected_service_global_pairs"]==sem["selected_service_group_pairs"]==[list(x) for x in pairs],"manifest roots")
    require(not common.findall("xs:element",NS) and not enums.findall("xs:element",NS),"no Common/Enum globals")
    require([e.get("schemaLocation") for e in service.findall("xs:include",NS)]==[C,E],"service includes")
    require([e.get("schemaLocation") for e in common.findall("xs:include",NS)]==[E] and not enums.findall("xs:include",NS),"transitive closure")
    model(service.find(f"xs:complexType[@name='{RESP}']",NS),"choice",RESPONSE)
    model(service.find("xs:complexType[@name='VideoRecordingStateStructure']",NS),"sequence",STATE_MEMBERS)
    require(tuples(sem["service_sequences"]["VideoRecordingStateStructure"])==STATE_MEMBERS,"manifest nested sequence")
    require(p["xsd_authority"]=="candidate" and p["candidate_provenance"]["explicit_opt_in_required"] and not p["candidate_provenance"]["official_promotion"],"candidate opt-in only")
    routes=load(ROOT/"sdk_manifest/routing_overrides_v0.1.json")["candidate_gates"]
    require(any(x.get("service_name")==S and x.get("service_version")=="2.4" and x.get("schema")==SX and x.get("authority")=="candidate" and x.get("explicit_opt_in_required") is True for x in routes),"candidate routing guard")
    model(service.find(f"xs:complexType[@name='{PAUSE}']",NS),"choice",PAUSE_MEMBERS)
    require(tuples(sem["service_choices"]["VideoRecordingStateResponseStructure"])==RESPONSE and tuples(sem["service_choices"]["PauseRecordingRRMRequestStruture"])==PAUSE_MEMBERS,"manifest choice")
    for owner,name,expected in [(service,"VideoRecordingStateEnumeration",STATES),(service,"RecordingSystemStartStopModeEnumeration",MODES),(enums,"ErrorCodeEnumeration",ERRORS)]:
        vals=[x.get("value") for x in owner.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]
        require(vals==expected,"enum "+name)
    for name in ("int","string","boolean"):
        model(common.find(f"xs:complexType[@name='IBIS-IP.{name}']",NS),"sequence",[("Value","xs:"+name,"1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")])
    for verb in ("Subscribe","Unsubscribe"):
        model(common.find(f"xs:complexType[@name='{verb}RequestStructure']",NS),"sequence",REQUEST)
        model(common.find(f"xs:complexType[@name='{verb}ResponseStructure']",NS),"choice",LIFECYCLE)
    require([o["operation"] for o in ops]==NAMES,"inventory")
    require([o["transport_method"] for o in ops]==["GET","GET","POST","GET","GET","GET","POST","POST"],"derived method")
    require(all(o["obligation"]=="UNRESOLVED" and o["condition"] is None and not o["automatic_probe_allowed"] for o in ops),"no duty or probe promotion")
    require(all(o["invocation_effect"]=="recording_state_change" and o["probe_policy"]=="explicit_opt_in_required" for o in ops[:5]),"control not a read")
    require(ops[5]["invocation_effect"]=="read_only" and ops[5]["probe_policy"]=="passive_only","read only passive")
    require([o["operation"] for o in ops if o["data_family"]=="VideoRecordingState"]==NAMES[5:],"one ordinary family")
    for i,o in enumerate(ops):
        if i<6:
            require(o["immediate_response_schema_ref"]["type"]==RESP and o["immediate_response_schema_ref"]["root"]==S+"."+NAMES[i]+"Response" and tuples(o["response_members"])==RESPONSE,"exact shared response")
            require((o["request_schema_ref"] is None if i!=2 else o["request_schema_ref"]["type"]==PAUSE and tuples(o["request_members"])==PAUSE_MEMBERS),"request")
        else:
            require(o["request_schema_ref"]["root"] is None and o["immediate_response_schema_ref"]["root"] is None and tuples(o["request_members"])==REQUEST and tuples(o["response_members"])==LIFECYCLE,"type-only lifecycle")
    cb=ops[6]["callback_context"]
    require(cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]=="UNRESOLVED" and not cb["heartbeat_member_in_immediate_response"],"no callback binding")
    require(not sem["empty_response_roots"] and not sem["stop_recording_unconditional_off"] and not sem["shared_response_root_specific_state_constraint"],"no inferred state constraint")
    pins={x["source_id"]:x["expected_sha256"] for x in load(ROOT/"audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_locs(value):
        if isinstance(value,dict):
            if {"source_id","sha256","printed_pages"}<=value.keys():
                require(pins.get(value["source_id"])==value["sha256"] and all(n>0 for n in value["printed_pages"]),"source pin")
            for child in value.values(): check_locs(child)
        elif isinstance(value,list):
            for child in value: check_locs(child)
    check_locs(data)
    require((ROOT/p["normative_scope_review"]["source_review"]).is_file(),"source report")
    return p

def test_vrs24_negative_controls(data):
    mutations=[
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"].append(p["operations"][0])),
        ("wrong dependency",lambda p:p["dependency_closure"].update({C:"0"*40})),
        ("official promotion",lambda p:p.update(xsd_authority="official")),
        ("remove opt-in",lambda p:p["candidate_provenance"].update(explicit_opt_in_required=False)),
        ("promote candidate",lambda p:p["candidate_provenance"].update(official_promotion=True)),
        ("wrong PR",lambda p:p["candidate_provenance"].update(upstream_pr=29)),
        ("wrong external closure",lambda p:p["candidate_provenance"]["external_closure_byte_identity"].update({SX:"0"*40})),
        ("wrong source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("mandatory duty",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional duty",lambda p:p["operations"][1].update(obligation="OPTIONAL")),
        ("control read-only",lambda p:p["operations"][0].update(invocation_effect="read_only")),
        ("force stop read-only",lambda p:p["operations"][4].update(invocation_effect="read_only")),
        ("control probe",lambda p:p["operations"][3].update(automatic_probe_allowed=True)),
        ("read probe",lambda p:p["operations"][5].update(automatic_probe_allowed=True)),
        ("lifecycle probe",lambda p:p["operations"][6].update(automatic_probe_allowed=True)),
        ("invent POST",lambda p:p["operations"][0].update(transport_method="POST")),
        ("invent control request",lambda p:p["operations"][4].update(request_schema_ref={"root":"ForceStopRecordingRequest"})),
        ("corrected type alias",lambda p:p["operations"][2]["request_schema_ref"].update(type=S+".PauseRecordingRRMRequestStructure")),
        ("pause GET",lambda p:p["operations"][2].update(transport_method="GET")),
        ("control family peer",lambda p:p["operations"][0].update(data_family="VideoRecordingState")),
        ("self-proving condition",lambda p:p["normative_scope_review"].update(condition_evidence_must_be_independent=False)),
        ("fault on unknown",lambda p:p["normative_scope_review"].update(false_or_unknown_condition_fault_allowed=True)),
        ("lifecycle root",lambda p:p["operations"][6]["request_schema_ref"].update(root=S+".SubscribeVideoRecordingStateRequest")),
        ("generic wire root",lambda p:p["operations"][7]["immediate_response_schema_ref"].update(root="UnsubscribeResponse")),
        ("flatten candidate response",lambda p:p["operations"][5].update(response_members=[{"name":"State","type":"VideoRecordingStateEnumeration","min_occurs":"1","max_occurs":"1"}])),
        ("optional nested State",lambda p:p["vrs_semantic_review"]["service_sequences"]["VideoRecordingStateStructure"][0].update(min_occurs="0")),
        ("required fill",lambda p:p["vrs_semantic_review"]["service_sequences"]["VideoRecordingStateStructure"][1].update(min_occurs="1")),
        ("required mode",lambda p:p["vrs_semantic_review"]["service_sequences"]["VideoRecordingStateStructure"][2].update(min_occurs="1")),
        ("reversed inner order",lambda p:p["vrs_semantic_review"]["service_sequences"]["VideoRecordingStateStructure"].reverse()),
        ("sequence instead of choice",lambda p:p["operations"][5]["response_context"].update(compositor="sequence")),
        ("empty response",lambda p:p["vrs_semantic_review"]["empty_response_roots"].append(S+".GetVideoRecordingStateResponse")),
        ("mandatory OFF",lambda p:p["vrs_semantic_review"].update(stop_recording_unconditional_off=True)),
        ("root-specific state",lambda p:p["vrs_semantic_review"].update(shared_response_root_specific_state_constraint=True)),
        ("positive pause invented",lambda p:p["vrs_semantic_review"].update(pause_interval_positive_constraint_in_xsd=True)),
        ("archive range invented",lambda p:p["vrs_semantic_review"].update(alarm_archive_fill_level_range_constraint_in_xsd=True)),
        ("unsupported enum",lambda p:p["operations"][6]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("HTTP ACK",lambda p:p["operations"][6]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("XML ACK",lambda p:p["operations"][6]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback QName",lambda p:p["operations"][6]["callback_context"].update(payload_schema_ref={"root":"DataAcceptedResponse"})),
        ("heartbeat",lambda p:p["operations"][6]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("UDP binding",lambda p:p["vrs_semantic_review"].update(udp_status_binding="MANDATORY")),
        ("runtime promotion",lambda p:p["vrs_semantic_review"].update(supplemental_runtime_consumption=True)),
        ("minimum deployment",lambda p:p["service_presence"].update(minimum_instances=1)),
        ("fallback alias",lambda p:p["operations"][0].update(operation="StartRingRecording")),
        ("stop alias",lambda p:p["operations"][3].update(operation="StopRecordingERM")),
    ]
    for label,mutate in mutations:
        trial=copy.deepcopy(data); mutate(trial["profiles"][0])
        try: verify_vrs24(trial)
        except (ValueError,ValidationError): print("OK VRS V2.4 candidate negative control rejected:",label)
        else: raise ValueError("unexpected accepted mutation: "+label)
    return len(mutations)

def test_vrs24_xml():
    schema=etree.XMLSchema(parsed(ROOT/SX)); outcomes=[]
    def check(selected,root,body,expected,label,attrs=""):
        node=etree.fromstring(f"<{root}{attrs}>{body}</{root}>".encode(),etree.XMLParser(resolve_entities=False,no_network=True))
        require(selected.validate(node)==expected,label)
        outcomes.append(expected)
        print("OK VRS V2.4 candidate XML",label,"valid" if expected else "invalid")
    # Compile both exact editions; identical root names do not imply identical wire shapes.
    historical=ROOT/"IBIS-IP_VideoRecordingService_V2.0.xsd"
    require(blob(historical)=="6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7","historical official blob")
    official=etree.XMLSchema(parsed(historical))
    def nested(body):
        return "<VideoRecordingState>"+body+"</VideoRecordingState>"
    state="<State>RRM</State>"
    fill="<AlarmArchiveFillLevel><Value>50</Value></AlarmArchiveFillLevel>"
    mode="<StartStopMode>CVCU</StartStopMode>"
    err="<OperationErrorMessage><Value>error</Value><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>"
    for name in NAMES[:6]:
        root=S+"."+name+"Response"
        # All four optional-member combinations, in declaration order.
        for label,body in [("state only",state),("state fill",state+fill),("state mode",state+mode),("all nested",state+fill+mode)]:
            check(schema,root,nested(body),True,name+" "+label)
            check(official,root,nested(body),False,name+" official rejects "+label)
        check(schema,root,err,True,name+" error only")
        check(official,root,err,True,name+" historical error only")
        for label,body in [("flat state",state),("flat fill",fill),("flat mode",mode)]:
            check(schema,root,body,False,name+" "+label)
            check(official,root,body,True,name+" historical "+label)
        # Reject empty choice, dual branches, duplicates, wrong order and nesting.
        invalid=[("empty outer",""),("empty inner",nested("")),("missing state",nested(fill+mode)),
                 ("duplicate state",nested(state+state)),("duplicate fill",nested(state+fill+fill)),
                 ("duplicate mode",nested(state+mode+mode)),("fill before state",nested(fill+state)),
                 ("mode before fill",nested(state+mode+fill)),("mode before state",nested(mode+state)),
                 ("nested error",nested(state+err)),("both outer branches",nested(state)+err),
                 ("both outer reversed",err+nested(state)),("duplicate outer",nested(state)+nested(state)),
                 ("duplicate error",err+err),("flat and nested",state+nested(state)),
                 ("unknown state",nested("<State>Unknown</State>")),
                 ("unknown mode",nested(state+"<StartStopMode>Unknown</StartStopMode>")),
                 ("unwrapped fill",nested(state+"<AlarmArchiveFillLevel>50</AlarmArchiveFillLevel>")),
                 ("unwrapped error","<OperationErrorMessage>error</OperationErrorMessage>"),
                 ("missing error Value","<OperationErrorMessage><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>"),
                 ("unsupported code",err.replace("DataNotValid","OperationNotSupported")),
                 ("overflow",nested(state+fill.replace("50","2147483648"))),
                 ("underflow",nested(state+fill.replace("50","-2147483649"))),
                 ("incorrect case",nested("<state>RRM</state>")),
                 ("extra inner field",nested(state+"<Heartbeat>10</Heartbeat>"))]
        for label,body in invalid: check(schema,root,body,False,name+" "+label)
        for value in STATES: check(schema,root,nested("<State>"+value+"</State>"),True,name+" state "+value)
        for value in MODES: check(schema,root,nested(state+mode.replace("CVCU",value)),True,name+" mode "+value)
        for value in ERRORS:
            check(schema,root,err.replace("DataNotValid",value),True,name+" error "+value)
            check(schema,root,nested(state+fill.replace("</AlarmArchiveFillLevel>","<ErrorCode>"+value+"</ErrorCode></AlarmArchiveFillLevel>")),True,name+" fill code "+value)
        # xs:int is not a percentage or positivity restriction.
        for value in (-2147483648,-1,0,100,101,2147483647):
            check(schema,root,nested(state+fill.replace("50",str(value))),True,name+" signed fill "+str(value))
    root=S+".PauseRecordingRRMRequest"
    for n in (-2147483648,-1,0,120,2147483647):
        check(schema,root,f"<PauseInterval><Value>{n}</Value></PauseInterval>",True,"pause int "+str(n))
    interval="<PauseInterval><Value>120</Value></PauseInterval>"
    for body,label in [("","empty"),(interval+interval,"duplicate"),("<PauseInterval>120</PauseInterval>","unwrapped"),("<PauseInterval><Value>2147483648</Value></PauseInterval>","overflow"),("<PauseInterval><ErrorCode>DataNotValid</ErrorCode></PauseInterval>","missing Value")]:
        check(schema,root,body,False,"pause "+label)
    check(schema,root,interval,True,"exact historical xsi:type",' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="'+PAUSE+'"')
    check(schema,root,interval,False,"corrected type alias",' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="'+S+'.PauseRecordingRRMRequestStructure"')
    for alias in (PAUSE,S+".PauseRecordingRRMRequestStructure",S+".PauseRecordingRequest",S+".StartRingRecordingResponse",S+".StopRecordingERMResponse",S+".VideoRecordingStateResponse","VideoRecordingState","VideoRecordingStateStructure"):
        check(schema,alias,interval,False,"absent alias "+alias)
    for name in NAMES[:6]:
        if name!="PauseRecordingRRM": check(schema,S+"."+name+"Request","",False,"absent request "+name)
    ip="<Client-IP-Address><Value>192.0.2.2</Value></Client-IP-Address>"
    optional="<ReplyPort><Value>8080</Value></ReplyPort><ReplyPath><Value>/callback</Value></ReplyPath>"
    active="<Active><Value>true</Value></Active>"
    with tempfile.TemporaryDirectory(prefix="vrs24_") as folder:
        folder=Path(folder)
        for name in BLOBS: shutil.copyfile(ROOT/name,folder/name)
        test_xsd=folder/"test_types.xsd"
        roots="".join(f'<xs:element name="Test{v}{k}" type="{v}{k}Structure"/>' for v in ("Subscribe","Unsubscribe") for k in ("Request","Response"))
        test_xsd.write_text('<xs:schema xmlns:xs="'+NS["xs"]+'"><xs:include schemaLocation="'+SX+'"/>'+roots+'</xs:schema>',encoding="utf-8")
        typed=etree.XMLSchema(parsed(test_xsd))
        for verb in ("Subscribe","Unsubscribe"):
            for name,body in [(verb+"Request",ip),(verb+"Response",active),(S+"."+verb+"VideoRecordingStateRequest",ip),(S+"."+verb+"VideoRecordingStateResponse",active),(S+"."+verb+"DisplayStateRequest",ip)]:
                check(schema,name,body,False,"absent wire root "+name)
            for label,body,valid in [("IP",ip,True),("full fields",ip+optional,True),("missing IP",optional,False),("Reply-Path alias",ip+optional.replace("ReplyPath","Reply-Path"),False),("extra PauseInterval",ip+interval,False)]:
                check(typed,"Test"+verb+"Request",body,valid,verb+" "+label)
            for label,body,valid in [("active",active,True),("error",err,True),("both",active+err,False),("empty","",False),("Heartbeat",active+"<Heartbeat>PT10S</Heartbeat>",False),("unsupported enum",err.replace("DataNotValid","OperationNotSupported"),False),("missing Value","<OperationErrorMessage><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>",False)]:
                check(typed,"Test"+verb+"Response",body,valid,verb+" "+label)
    for alias in (S+".VideoRecordingStateNotification",S+".DataAcceptedResponse","DataAcceptedResponse"):
        check(schema,alias,"",False,"absent receipt or notification "+alias)
    return sum(outcomes),len(outcomes)-sum(outcomes)

if __name__=="__main__":
    data=load(MANIFEST)
    verify_vrs24(data)
    negatives=test_vrs24_negative_controls(data)
    valid,invalid=test_vrs24_xml()
    print(f"PASSED: VRS V2.4 candidate 8 reviewed unresolved operations; seven globals and local group members; one ordinary family; {negatives} rejected manifest controls; {valid} valid/{invalid} invalid XML controls; zero probes")
