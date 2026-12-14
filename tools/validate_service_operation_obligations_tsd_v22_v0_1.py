#!/usr/bin/env python3
"""Offline TSD V2.2 snapshot, exact selected roots and contextual controls.
No wire adapter, network calls or automatic probes. Test wrappers are in memory.
"""
from copy import deepcopy
from itertools import product
import xml.etree.ElementTree as ET
from lxml import etree
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from validate_service_operation_obligations_tsd_v21_v0_1 import (
    ROOT, NS, FIELDS, FAMILIES, VERBS, S, load, require, blob, pairs, members,
    fixture_termination
)

TSD22, TSD22_SCHEMA, TSD22_VALIDATOR = "sdk_manifest/service_operation_obligations_tsd_v22_v0.1.json", "sdk_manifest/service_operation_obligations_tsd_v22_v0.1.schema.json", "tools/validate_service_operation_obligations_tsd_v22_v0_1.py"
SX, CX, EX = "IBIS-IP_TrainSetDataService_V2.2.xsd", "IBIS-IP_common_V2.2.xsd", "IBIS-IP_Enumerations_V2.2.xsd"
BLOBS = {"IBIS-IP_TrainSetDataService_V2.2.xsd":"7a132894c281d613e16514a6fa1bcbffe713d066","IBIS-IP_common_V2.2.xsd":"468fee6d177e7185dbcd5d3f90cfb114e29e01ae","IBIS-IP_Enumerations_V2.2.xsd":"2a23b512379b18e8f122ac1272cef8229fb86283"}
ERRORS = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid","OperationNotSupported"]
PROFILE = "xsd:TrainSetDataService@2.2:official"
ENUM_GLOBALS = ["RailSubmode","CoachSubmode","MetroSubmode","BusSubmode","TramSubmode","WaterSubmode","AirSubmode","TelecabinSubmode","FunicularSubmode","TaxiSubmode","SelfDriveSubmode"]

def verify_tsd22(data):
    schema = load(TSD22_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p = data["profiles"][0]
    require(p["profile_id"] == PROFILE and p["dependency_closure"] == BLOBS and all(blob(f)==b for f,b in BLOBS.items()), "exact closure bytes")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS), "official authority")
    x,c,e = [ET.parse(ROOT/f).getroot() for f in (SX,CX,EX)]
    includes = lambda n: {a.get("schemaLocation") for a in n.findall("xs:include", NS)}
    require(includes(x)=={CX,EX} and includes(c)=={EX} and not includes(e), "exact include graph; no CIS")
    group = x.find("xs:group[@name='TrainSetDataServiceOperations']/xs:sequence", NS)
    require(group is not None, "group exists")
    local,glob = dict(pairs(group)),dict(pairs(x))
    expected_local,expected_global = {},{}
    require(len(pairs(group))==12 and len(pairs(x))==10, "12 local/10 global")
    sem=p["tsd_semantic_review"]
    require([n for n,t in pairs(c)]==sem["generic_common_roots"], "five exact generic Common globals")
    enum_elements=[dict(name=a.get("name"),type=a.get("type"),default_value=a.get("default")) for a in e.findall("xs:element",NS)]
    expected_enum=[dict(name=n,type=n+"Enumeration",default_value="unknown") for n in ENUM_GLOBALS]
    require(enum_elements==expected_enum==sem["enum_global_elements"] and sem["enum_global_count"]==11, "eleven exact NetEx submode globals")
    require(len(pairs(x))+len(pairs(c))+len(pairs(e))==sem["complete_closure_global_count"]==26 and not sem["enum_globals_are_service_operations"], "closure inventory is not service inventory")
    require([a.get("value") for a in e.findall("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration", NS)]==ERRORS, "exact enum")
    for typ in ("string","NMTOKEN","boolean","int","duration"):
        require([(a["name"],a["type"],a["min_occurs"]) for a in members(c,"IBIS-IP."+typ,"sequence")]==[("Value","xs:"+typ,"1"),("ErrorCode","ErrorCodeEnumeration","0")], "wrapper")
    pins = {a["source_id"]:a["expected_sha256"] for a in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_locs(value):
        if isinstance(value,dict):
            if {"source_id","sha256","printed_pages","section","table"} <= set(value):
                require(value["source_id"] in p["document_source_ids"]+p["supplemental_source_ids"] and value["sha256"]==pins[value["source_id"]], "pinned source")
                require(value["printed_pages"] and all(type(n) is int and n>0 for n in value["printed_pages"]), "actual page")
            else:
                for a in value.values(): check_locs(a)
        elif isinstance(value,list):
            for a in value: check_locs(a)
    check_locs(p)
    require([o["operation"] for o in p["operations"]]==[v+f for f in FAMILIES for v in VERBS], "exact six operations")
    for o in p["operations"]:
        v = next(v for v in VERBS if o["operation"].startswith(v))
        f=o["data_family"]
        req,resp=S+"."+v+f+"Request",S+"."+v+f+"Response"
        life,sub=v!="Retrieve",v=="Subscribe"
        rt=S+".TrainSet"+v+"RequestStructure" if life else req+"Structure"
        at=v+"ResponseStructure" if life else resp+"Structure"
        event=S+".Retrieve"+f+"ResponseStructure"
        expected_local.update({req:rt,resp:at})
        expected_global[req]=rt
        if not life or sub: expected_global[resp]=event if sub else at
        require(o["request_schema_ref"]==dict(filename=SX,root=req,type=rt,declaration_scope="service_global_element"), "request binding")
        require(o["immediate_response_schema_ref"]==dict(filename=SX,root=None if life else resp,type=at,declaration_scope="service_group_local_element" if life else "service_global_element"), "immediate role, no local promoted root")
        require(o["immediate_response_local_element"]==resp and not o["generic_ack_wire_root_required"],"local declaration, no invented wire obligation")
        require(o["generic_ack_schema_ref"]==(dict(filename=CX,root=v+"Response",type=at,declaration_scope="common_global_element") if life else None),"separate generic global")
        require(o["request_members"]==members(x,rt,"sequence") and o["response_members"]==members(c if life else x,at,"sequence"), "exact members")
        require(o["documented_request_type"]==rt and o["documented_response_type"]==at,"detail type")
        require(o["literal_inventory_request_type"]==(S+".Retrieve"+f+"RequestStructure" if v=="Unsubscribe" else rt),"stale inventory preserved separately")
        require(o["xsd_structure"]["service_group_members"]==[req,resp] and o["xsd_structure"]["service_global_elements"]==([req] if v=="Unsubscribe" else [req,resp]),"per-row declarations")
        require(o["transport_method"]=="POST" and o["selection_parameters"]==["CoachNumber"] and o["obligation"]=="UNRESOLVED" and o["condition"] is None and not o["automatic_probe_allowed"],"no unsupported duty or probe")
        if sub:
            cb=o["callback_context"]
            require(cb["payload_schema_ref"]==dict(filename=SX,root=resp,type=event,declaration_scope="service_global_element"),"event root and type")
            require(cb["http_ack_requirement"]==cb["xml_ack_requirement"]=="UNRESOLVED" and cb["heartbeat"]=="optional_nonzero_if_offered","conditional heartbeat only")
        else: require(o["callback_context"] is None,"no invented event")
    require(local==expected_local and glob==expected_global,"exact local/global inventories")
    require([n for n,t in pairs(group)]==[S+"."+v+f+suffix for v in VERBS for f in FAMILIES for suffix in ("Request","Response")],"exact service group order")
    for v in VERBS[1:]:
        require(members(c,v+"RequestStructure","sequence")==p["tsd_semantic_review"]["common_callback_request_members"],"generic callback only")
        require(members(x,S+".TrainSet"+v+"RequestStructure","sequence")==members(c,v+"RequestStructure","sequence")+[dict(name="CoachNumber",type="IBIS-IP.string",min_occurs="1",max_occurs="1")],"dedicated callback plus coach")
    trip=members(c,"TripInformationStructure","sequence")
    require(trip[3]["name"]=="TimetableDelay" and trip[3]["type"]=="IBIS-IP.int" and trip[4]["max_occurs"]=="1","selected Common")
    delay=c.find("xs:complexType[@name='TripInformationStructure']/xs:sequence/xs:element[@name='TimetableDelay']",NS)
    require("Delay in seconds" in "".join(delay.itertext()),"annotation not conversion")
    reg=load("audit_registry/supplemental_documentation_findings_v0.2.json")
    require(set(p["tsd_semantic_review"]["documentation_findings"]) <= {a["finding_id"] for a in reg["entries"]},"documentation references")
    fam=p["parameterized_family_model"]
    require(fam["scope_fields"]==FIELDS and not fam["ordinary_get_clauses_apply"] and not fam["universal_all_three_equality"],"separate relations")
    require([g["operations"] for g in fam["families"]]==[{v:v+f for v in VERBS} for f in FAMILIES],"two exact special families")

def test_tsd22_negative_controls(data):
    controls=[
        ("wrong blob",lambda p:p["dependency_closure"].update({CX:"0"*40})),
        ("wrong authority",lambda p:p.update(xsd_authority="candidate")),
        ("wrong version",lambda p:p.update(service_version="2.1")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("ordinary Get",lambda p:p["operations"][0].update(operation="GetTripRef")),
        ("missing dedicated binding",lambda p:p["operations"][1]["request_schema_ref"].update(root=None)),
        ("borrow Retrieve type",lambda p:p["operations"][1]["request_schema_ref"].update(type=S+".RetrieveTripRefRequestStructure")),
        ("local ACK promoted to global",lambda p:p["operations"][1]["immediate_response_schema_ref"].update(root=S+".SubscribeTripRefResponse")),
        ("invented Unsubscribe response root",lambda p:p["operations"][2]["immediate_response_schema_ref"].update(root=S+".UnsubscribeTripRefResponse")),
        ("mandatory generic wire root",lambda p:p["operations"][1].update(generic_ack_wire_root_required=True)),
        ("rewrite stale inventory",lambda p:p["operations"][2].update(literal_inventory_request_type=S+".TrainSetUnsubscribeRequestStructure")),
        ("wrong event family",lambda p:p["operations"][4]["callback_context"]["payload_schema_ref"].update(type=S+".RetrieveTripRefResponseStructure")),
        ("missing coach",lambda p:p["operations"][1]["request_members"].pop()),
        ("mandatory duty",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("probe",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("GET method",lambda p:p["operations"][0].update(transport_method="GET")),
        ("callback ACK",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("mandatory heartbeat",lambda p:p["parameterized_family_model"]["families"][0]["heartbeat_relation"].update(mandatory_offer=True)),
        ("zero monitoring",lambda p:p["parameterized_family_model"]["families"][0]["heartbeat_relation"].update(absent_or_zero_monitoring=True)),
        ("automatic renewal",lambda p:p["parameterized_family_model"]["families"][0]["heartbeat_relation"].update(automatic_renewal_allowed=True)),
        ("outer error choice",lambda p:p["operations"][0]["response_context"].update(compositor="choice")),
        ("waive Active",lambda p:p["operations"][2]["response_members"][0].update(min_occurs="0")),
        ("universal unsupported encoding",lambda p:p["operations"][1]["response_context"].update(universal_unsupported_encoding_established=True)),
        ("ordinary group closure",lambda p:p["parameterized_family_model"].update(ordinary_get_clauses_apply=True)),
        ("all three equality",lambda p:p["parameterized_family_model"].update(universal_all_three_equality=True)),
        ("missing coach scope",lambda p:p["parameterized_family_model"]["scope_fields"].remove("coach")),
        ("mandatory both",lambda p:p["parameterized_family_model"]["alternative_retrieve"].update(both_required=True)),
        ("exclusive alternatives",lambda p:p["parameterized_family_model"]["alternative_retrieve"].update(exclusive_or=True)),
        ("unit conversion",lambda p:p["tsd_semantic_review"].update(unit_conversion_allowed=True)),
        ("discovery runtime rule",lambda p:p["tsd_semantic_review"]["discovery_context"].update(runtime_rule_added=True)),
        ("drop source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("omit Enum globals",lambda p:p["tsd_semantic_review"].update(enum_global_count=0,enum_global_elements=[])),
        ("Enum globals promoted to operations",lambda p:p["tsd_semantic_review"].update(enum_globals_are_service_operations=True)),
        ("wrong closure count",lambda p:p["tsd_semantic_review"].update(complete_closure_global_count=15)),
    ]
    for name,mutate in controls:
        trial=deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_tsd22(trial)
        except (ValueError,ValidationError): print("OK TSD V2.2 negative control rejected:",name)
        else: raise ValueError("TSD V2.2 accepted invalid "+name)
    return len(controls)

def test_tsd22_xml_controls():
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX)))
    # Exact local group tested through an in-memory wrapper, never a production root.
    wrapper='<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"><xs:include schemaLocation="'+SX+'"/><xs:element name="TestTSD22Group"><xs:complexType><xs:group ref="TrainSetDataServiceOperations"/></xs:complexType></xs:element></xs:schema>'
    grouped=etree.XMLSchema(etree.fromstring(wrapper.encode(),base_url=(ROOT/"test-only.xsd").as_uri()))
    def tag(n,b): return "<"+n+">"+b+"</"+n+">"
    def val(n,v): return tag(n,tag("Value",v))
    coach=val("CoachNumber","coach-2")
    ip=val("Client-IP-Address","192.0.2.1")
    optional=val("ReplyPort","8080")+val("ReplyPath","/test")
    err=tag("OperationErrorMessage",tag("Value","test")+tag("ErrorCode","OperationNotSupported"))
    err_missing=tag("OperationErrorMessage",tag("ErrorCode","OperationNotSupported"))
    active=val("Active","true")
    hb=val("Heartbeat","PT30S")
    zero=val("Heartbeat","PT0S")
    stop=val("StopIndex","1")+val("StopRef","stop1")+'<StopName><Value>Test</Value><Language>en</Language></StopName><DisplayContent><LineInformation><LineRef><Value>line1</Value></LineRef></LineInformation><Destination><DestinationRef><Value>dest1</Value></DestinationRef></Destination></DisplayContent>'
    bodies={"TripRef":val("TripRef","trip1"),"TripInformation":tag("TripInformation",val("TripRef","trip1")+tag("StopSequence",tag("StopPoint",stop)*2)+val("TimetableDelay","-20"))}
    cases=[]
    for f in FAMILIES:
        body=bodies[f]
        req,resp=S+".Retrieve"+f+"Request",S+".Retrieve"+f+"Response"
        for root,b,ok in [(req,coach,True),(req,"",False),(req,ip+coach,False),(resp,body,True),(resp,"",False),(resp,err,False),(resp,body+err,False)]:
            cases.append((schema,tag(root,b),ok))
        for v in VERBS[1:]:
            r=S+"."+v+f+"Request"
            for b,ok in [(ip+coach,True),(ip+optional+coach,True),(coach,False),(ip,False),(coach+ip,False)]:
                cases.append((schema,tag(r,b),ok))
        event=S+".Subscribe"+f+"Response"
        cases.extend([(schema,tag(event,body),True),(schema,tag(event,bodies["TripInformation" if f=="TripRef" else "TripRef"]),False),(schema,tag(event,active+hb),False),(schema,tag(S+".Unsubscribe"+f+"Response",active),False)])
    for root,rows in [("SubscribeResponse",[("",True),(active,True),(hb,True),(zero,True),(active+hb+err,True),(err,True),(err_missing,False),(hb+active,False),(val("Heartbeat","30"),False),(bodies["TripRef"],False)]),("UnsubscribeResponse",[(active,True),(active+err,True),(err,False),("",False),(active+hb,False),(active+err_missing,False)])]:
        cases.extend((schema,tag(root,b),ok) for b,ok in rows)
    def group_payload(ref_ack,info_ack,unsub_ack):
        # Actual source group order: both Retrieves, both Subscribes, both Unsubscribes.
        result=[]
        for v in VERBS:
            for f in FAMILIES:
                prefix=S+"."+v+f
                a,b=(coach,bodies[f]) if v=="Retrieve" else (ip+coach,(ref_ack if f=="TripRef" else info_ack) if v=="Subscribe" else unsub_ack)
                result.extend([tag(prefix+"Request",a),tag(prefix+"Response",b)])
        return tag("TestTSD22Group","".join(result))
    for a,b,u,ok in [(active+hb,active,active,True),(bodies["TripRef"],active,active,False),(active,bodies["TripInformation"],active,False),(active,active,err,False),(err,err,active+err,True)]:
        cases.append((grouped,group_payload(a,b,u),ok))
    # Included simple globals are valid XML roots, not TSD operation roots.
    for n in ENUM_GLOBALS:
        cases.extend([(schema,tag(n,"unknown"),True),(schema,tag(n,"__audit_invalid_submode__"),False)])
    for check,xml,expected in cases:
        instance=etree.fromstring(xml.encode())
        result=check.validate(instance)
        require(result==expected,"XML control expected "+str(expected)+" "+xml[:140]+" "+str(check.error_log.last_error))
    return len(cases)

def test_tsd22_scoped_controls():
    count=0
    for family in FAMILIES:
        target=dict(zip(FIELDS,("provider-A",PROFILE,S,family,"master","coach-A","client-A","fixture-subscription")))
        evidence=dict(target,origin="independent",established=True)
        for applicable,observed in product((True,False,None),(True,False,None)):
            obs=[] if observed is None else [dict(evidence,established=observed)]
            result=fixture_termination(target,obs,applicable)
            require(result["termination_required"]==(applicable is True and observed is True) and result["manufacturer_verdict"] is None,"conditional termination only")
            count+=1
        for field in FIELDS:
            require(not fixture_termination(target,[dict(evidence,**{field:"different"})],True)["termination_required"],"wrong scope "+field)
            count+=1
        for obs in ([dict(evidence,origin="inferred")],[dict(evidence,established="true")],[evidence,dict(evidence,established=False)]):
            require(not fixture_termination(target,obs,True)["termination_required"],"no inferred/malformed/conflict duty")
            count+=1
        # Audit fixture only. Offered duration has been independently classified;
        # no duration parsing, timing, scheduling or runtime renewal is implemented.
        def heartbeat_relation(observations, applicable, offered):
            matching=fixture_termination(target,observations,applicable)
            return dict(monitoring_expected=matching["termination_required"] and offered=="valid_nonzero",
                        automatic_renewal=False,manufacturer_verdict=None)
        for applicable,offered in product((True,False,None),("valid_nonzero","zero","absent","unknown","invalid")):
            result=heartbeat_relation([evidence],applicable,offered)
            require(result["monitoring_expected"]==(applicable is True and offered=="valid_nonzero") and not result["automatic_renewal"] and result["manufacturer_verdict"] is None,"conditional offered heartbeat")
            count+=1
        for field in FIELDS:
            require(not heartbeat_relation([dict(evidence,**{field:"different"})],True,"valid_nonzero")["monitoring_expected"],"heartbeat wrong scope")
            count+=1
        for obs in ([],[dict(evidence,origin="inferred")],[evidence,dict(evidence,established=False)]):
            require(not heartbeat_relation(obs,True,"valid_nonzero")["monitoring_expected"],"heartbeat unresolved scope")
            count+=1
    return count

def main():
    data=load(TSD22)
    verify_tsd22(data)
    n=test_tsd22_negative_controls(data)
    x=test_tsd22_xml_controls()
    f=test_tsd22_scoped_controls()
    print(f"PASSED TSD V2.2 standalone: 6 reviewed unresolved operations, 2 separate parameterized families, {n} negative controls, {x} XML controls, {f} scoped fixtures; zero probes")

if __name__=="__main__":
    main()
