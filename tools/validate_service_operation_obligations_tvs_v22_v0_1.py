#!/usr/bin/env python3
"""TVS V2.2 exact selected schema, original-source inventory and offline controls."""
from pathlib import Path
from collections import Counter
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from lxml import etree
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
TVS22, TVS22_SCHEMA, TVS22_VALIDATOR = "sdk_manifest/service_operation_obligations_tvs_v22_v0.1.json", "sdk_manifest/service_operation_obligations_tvs_v22_v0.1.schema.json", "tools/validate_service_operation_obligations_tvs_v22_v0_1.py"
S = "TicketValidationService"
SX, CX, EX = "IBIS-IP_TicketValidationService_V2.2.xsd", "IBIS-IP_common_V2.2.xsd", "IBIS-IP_Enumerations_V2.2.xsd"
BLOBS = {"IBIS-IP_TicketValidationService_V2.2.xsd":"5a4be2b2ba66860f035777ec0458dba0790880e1","IBIS-IP_common_V2.2.xsd":"468fee6d177e7185dbcd5d3f90cfb114e29e01ae","IBIS-IP_Enumerations_V2.2.xsd":"2a23b512379b18e8f122ac1272cef8229fb86283"}
D, B, G, C = "TVS_V2.2", "VDV301-2_BASE_V2.0", "VDV301-2_GC_V2.2", "COMMON_V2.2"
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
FAMILIES = ("CurrentTariffStop","Razzia","CurrentLine","VehicleData")
NAMES = tuple(v+f for f in FAMILIES for v in ("Get","Subscribe","Unsubscribe"))+("RetrieveTripData",)
COMMON_NAMES = ("SubscribeRequest","SubscribeResponse","UnsubscribeRequest","UnsubscribeResponse","DataAcceptedResponse")
ENUM_ROOTS = tuple(x+"Submode" for x in ("Rail","Coach","Metro","Bus","Tram","Water","Air","Telecabin","Funicular","Taxi","SelfDrive"))
DETAILS = (([14],"3.1","Tables 1–2"),([14],"3.2",None),([14],"3.3",None),
           ([14,15],"3.4","Tables 3–4"),([15],"3.5",None),([15],"3.6",None),
           ([15],"3.7","Tables 5–6"),([16],"3.8",None),([16],"3.9",None),
           ([16],"3.10","Tables 7–8"),([16],"3.11",None),([17],"3.12",None),
           ([17],"3.13","Tables 9–11"))
ERROR_CODES = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid","OperationNotSupported"]

def load(path): return json.loads((ROOT/path).read_text(encoding="utf-8"))
def require(ok, msg):
    if not ok: raise ValueError(msg)
def blob(path):
    raw=(ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
def members(root, typename, compositor):
    node=root.find(f"xs:complexType[@name='{typename}']/xs:{compositor}",NS)
    require(node is not None,"missing compositor "+typename)
    return [dict(name=e.get("name"),type=e.get("type"),min_occurs=e.get("minOccurs","1"),max_occurs=e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]
def tuples(rows): return [(a["name"],a["type"],a["min_occurs"],a["max_occurs"]) for a in rows]
def pairs(node): return [(e.get("name"),e.get("type")) for e in node.findall("xs:element",NS)]
def schema_ref(name, generic=False):
    if name is None: return None
    return dict(filename=CX if generic else SX,root=name,type=name+"Structure",declaration_scope="common_global_element" if generic else "service_global_element")

def verify_tvs22(data):
    schema=load(TVS22_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require(p["profile_id"]=="xsd:TicketValidationService@2.2:official" and p["dependency_closure"]==BLOBS,"exact authority")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official closure")
    x,c,e=[ET.parse(ROOT/f).getroot() for f in (SX,CX,EX)]
    require({n.get("schemaLocation") for n in x.findall("xs:include",NS)}=={CX,EX}
            and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX}
            and not e.findall("xs:include",NS),"exact includes")
    common_pairs=[(n,n+"Structure") for n in COMMON_NAMES]
    require(pairs(c)==common_pairs,"actual Common globals")
    require(pairs(e)==[(n,n+"Enumeration") for n in ENUM_ROOTS] and all(z.get("default")=="unknown" for z in e.findall("xs:element",NS)),"actual Enum globals")
    g=x.find("xs:group[@name='TicketValidationServiceOperations']/xs:sequence",NS)
    require(g is not None and len(pairs(x))==6 and pairs(g)==pairs(x),"six service globals and local elements")
    tr=p["tvs_semantic_review"]
    require(tr["selected_common_global_pairs"]==[list(a) for a in common_pairs] and tr["selected_service_global_pairs"]==[list(a) for a in pairs(x)],"packaging manifest")
    require(tr["selected_enum_globals"]==[dict(root=n,type=n+"Enumeration",default_value="unknown") for n in ENUM_ROOTS],"enum packaging")
    pins={z["source_id"]:z["expected_sha256"] for z in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_locs(value):
        if isinstance(value,dict):
            if {"source_id","sha256","printed_pages","section","table"}<=set(value):
                require(value["source_id"] in (D,B,G,C) and value["sha256"]==pins[value["source_id"]],"exact original pin")
                require(value["printed_pages"] and all(type(n) is int and n>0 for n in value["printed_pages"]),"page locator")
            else:
                for v in value.values(): check_locs(v)
        elif isinstance(value,list):
            for v in value: check_locs(v)
    check_locs(p)
    require(p["document_source_ids"]==[D] and p["supplemental_source_ids"]==[B,G,C],"source separation")
    require([o["operation"] for o in p["operations"]]==list(NAMES),"13 names")
    declared=[]
    for i,o in enumerate(p["operations"]):
        n=NAMES[i]
        verb=next(v for v in ("Get","Subscribe","Unsubscribe","Retrieve") if n.startswith(v))
        life=verb in ("Subscribe","Unsubscribe")
        sub=verb=="Subscribe"
        retrieve=verb=="Retrieve"
        rr=verb+"Request" if life else S+"."+n+"Request" if retrieve else None
        sr=verb+"Response" if life else S+"."+n+"Response"
        req=rr+"Structure" if rr else None
        resp=sr+"Structure"
        require(o["request_schema_ref"]==schema_ref(rr,life) and o["immediate_response_schema_ref"]==schema_ref(sr,life),"exact refs "+n)
        require(o["documented_request_type"]==req and o["documented_response_type"]==("TicketValidationService.GetCurrentStopPointResponseStructure" if i==0 else resp),"documented stale label separate")
        roots=[] if life else [z for z in (rr,sr) if z]
        require(o["xsd_structure"]==dict(service_group_members=roots,service_global_elements=roots,common_types=[req,resp] if life else [],get_request_default_anytype=False),"service versus generic roots")
        if not life: declared.extend((a,a+"Structure") for a in roots)
        require(o["request_members"]==(members(c if life else x,req,"sequence") if req else []),"request declaration "+n)
        require(o["response_members"]==members(c if life else x,resp,"sequence" if life else "choice"),"response declaration "+n)
        require(o["transport_method"]==("GET" if verb=="Get" else "POST"),"method")
        require(o["data_family"]==n[len(verb):] and o["operation_kind"]==("query" if verb=="Get" else verb.lower()),"role/family")
        require(o["literal_inventory_name"]==n.replace("CurrentTariffStop","CurrentStopPoint"),"literal overview names")
        require(o["inventory_locator"]==dict(source_id=D,sha256=pins[D],printed_pages=[10,12],section="2.2",table=None),"bilingual overview")
        pages,sec,table=DETAILS[i]
        require(o["detail_locator"]==dict(source_id=D,sha256=pins[D],printed_pages=pages,section=sec,table=table),"detail body")
        require([(a["source_id"],a["printed_pages"]) for a in o["transport_locators"]]==[(B,[41,42]),(G,[35,36])],"base and GC method")
        require(o["obligation"]=="UNRESOLVED" and o["condition"] is None and o["review_state"]=="obligation_reviewed_unresolved","no support inference")
        nr=o["normative_review"]
        require(nr["independent_baseline"]=="UNRESOLVED" and nr["group_application"]==("not_a_documented_subscription_triplet" if retrieve else "conditional_shared_model_only") and not nr["client_invocation_duty_established"] and not nr["condition_false_or_unknown_fault_allowed"],"conditional group")
        require(o["selection_parameters"]==(["TripRef"] if retrieve else []),"TripRef only")
        require(o["probe_policy"]==("explicit_opt_in_required" if life else "passive_only") and o["automatic_probe_allowed"] is False and o["unsupported_response"] is None,"no probes or matcher")
        rc=o["response_context"]
        require(rc["compositor"]==("sequence" if life else "choice") and rc["operation_error_path"]=="OperationErrorMessage/ErrorCode" and rc["mandatory_value_in_error_wrapper"] and rc["operation_not_supported_enum_allowed"] and not rc["universal_unsupported_encoding_established"],"response boundary")
        if life: require(rc["active_cardinality"]==("0:1" if sub else "1:1") and rc["heartbeat_cardinality"]==("0:1" if sub else "0:0"),"generic multiplicity")
        cb=o["callback_context"]
        if sub:
            require(cb["change_notification_documented"] and cb["heartbeat"]=="optional_nonzero_if_offered" and cb["heartbeat_member_in_immediate_response"] and cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED","conditional Heartbeat no ACK")
        else: require(cb is None,"callback only subscribe")
    require(declared==pairs(x),"exact service coverage")
    require(Counter(o["transport_method"] for o in p["operations"])==Counter(GET=4,POST=9),"HTTP totals")
    for f in FAMILIES:
        require(Counter(o["operation_kind"] for o in p["operations"] if o["data_family"]==f)==Counter(query=1,subscribe=1,unsubscribe=1),"family coverage")
    for v in ("Subscribe","Unsubscribe"):
        require(tuples(members(c,v+"RequestStructure","sequence"))==[("Client-IP-Address","IBIS-IP.string","1","1"),("ReplyPort","IBIS-IP.int","0","1"),("ReplyPath","IBIS-IP.string","0","1")],"exact generic request")
    require(tuples(members(c,"SubscribeResponseStructure","sequence"))==[("Active","IBIS-IP.boolean","0","1"),("Heartbeat","IBIS-IP.duration","0","1"),("OperationErrorMessage","IBIS-IP.string","0","1")],"all optional Subscribe")
    require(tuples(members(c,"UnsubscribeResponseStructure","sequence"))==[("Active","IBIS-IP.boolean","1","1"),("OperationErrorMessage","IBIS-IP.string","0","1")],"mandatory Unsubscribe Active")
    for typ in ("string","boolean","int","dateTime","NMTOKEN","duration"):
        require(tuples(members(c,"IBIS-IP."+typ,"sequence"))==[("Value","xs:"+typ,"1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"exact wrapper "+typ)
    require(tuples(members(c,"InternationalTextType","sequence"))==[("Value","xs:string","1","1"),("Language","xs:language","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"InternationalTextType")
    for typ,expected in tr["service_data_members"].items():
        require(members(x,typ,"sequence")==expected,"nested structure "+typ)
    for typ,expected in tr["enum_values"].items():
        require([z.get("value") for z in e.findall(f"xs:simpleType[@name='{typ}']/xs:restriction/xs:enumeration",NS)]==expected,"enum "+typ)
    require(tr["enum_values"]["ErrorCodeEnumeration"]==ERROR_CODES and tr["enum_values"]["RouteDeviationEnumeration"]==["onroute","offroute","unknown"] and tr["enum_values"]["RouteDirectionEnumeration"]==["Forward","Backward","Clockwise","Counterclockwise","Other"],"enum boundary")
    require(tr["documented_families"]==list(FAMILIES) and tr["generic_subscription_operations_type_only"]==8 and not tr["literal_inventory_rename"]["alias_allowed"],"profile summary")
    reg=load("audit_registry/supplemental_documentation_findings_v0.2.json")
    a=[z for z in reg["entries"] if z["finding_id"]=="TVS-004"]
    require(len(a)==1 and a[0]["normative_authority"]=="documentation_only" and a[0]["sdk_disposition"]["active_sdk_consumption"] is False,"TVS-004 context only")
    require(p["service_presence"]["minimum_instances"] is None and p["service_presence"]["maximum_instances"] is None and p["service_presence"]["obligation"]=="UNRESOLVED","no deployment floor")

def test_tvs22_negative_controls(data):
    controls=[
        ("wrong dependency",lambda p:p["dependency_closure"].update({CX:"0"*40})),
        ("wrong authority",lambda p:p.update(xsd_authority="candidate")),
        ("wrong version",lambda p:p.update(service_version="2.3")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][1].update(operation="GetCurrentTariffStop")),
        ("stale formal name",lambda p:p["operations"][0].update(operation="GetCurrentStopPoint")),
        ("lost literal name",lambda p:p["operations"][0].update(literal_inventory_name="GetCurrentTariffStop")),
        ("shortened example name",lambda p:p["operations"][1].update(operation="SubscribeCurrentStop")),
        ("invented Get request",lambda p:p["operations"][0].update(request_schema_ref={"root":S+".GetCurrentTariffStopRequest"})),
        ("Get anyType",lambda p:p["operations"][0]["xsd_structure"].update(get_request_default_anytype=True)),
        ("old root",lambda p:p["operations"][0]["immediate_response_schema_ref"].update(root=S+".GetCurrentStopPointResponse")),
        ("invented service subscribe root",lambda p:p["operations"][1]["request_schema_ref"].update(root=S+".SubscribeCurrentTariffStopRequest")),
        ("lost actual Common root",lambda p:p["operations"][1]["request_schema_ref"].update(root=None)),
        ("wrong generic response",lambda p:p["operations"][2]["immediate_response_schema_ref"].update(type="SubscribeResponseStructure")),
        ("PDF Reply-Path",lambda p:p["operations"][1]["request_members"][2].update(name="Reply-Path")),
        ("optional client address",lambda p:p["operations"][1]["request_members"][0].update(min_occurs="0")),
        ("wrong response branch",lambda p:p["operations"][0]["response_members"][1].update(name="ErrorMessage")),
        ("mandatory Subscribe Active",lambda p:p["operations"][1]["response_members"][0].update(min_occurs="1")),
        ("optional Unsubscribe Active",lambda p:p["operations"][2]["response_members"][0].update(min_occurs="0")),
        ("V1 choice",lambda p:p["operations"][1]["response_context"].update(compositor="choice")),
        ("no heartbeat member",lambda p:p["operations"][1]["response_members"].pop(1)),
        ("mandatory heartbeat",lambda p:p["operations"][1]["response_members"][1].update(min_occurs="1")),
        ("heartbeat int",lambda p:p["operations"][1]["response_members"][1].update(type="IBIS-IP.int")),
        ("retrieve StopRef",lambda p:p["operations"][12]["request_members"][0].update(name="StopRef")),
        ("optional TripRef",lambda p:p["operations"][12]["request_members"][0].update(min_occurs="0")),
        ("retrieve GET",lambda p:p["operations"][12].update(transport_method="GET")),
        ("retrieve subscription family",lambda p:p["operations"][12].update(data_family="CurrentTariffStop")),
        ("invented inventory table",lambda p:p["operations"][0]["inventory_locator"].update(table="Table 1")),
        ("wrong source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("lost cited base",lambda p:p["operations"][0]["transport_locators"].pop(0)),
        ("mandatory Get",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional Subscribe",lambda p:p["operations"][1].update(obligation="OPTIONAL")),
        ("unconditional group",lambda p:p["operations"][1]["normative_review"].update(group_application="unconditional")),
        ("auto query",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("subscribe passive",lambda p:p["operations"][1].update(probe_policy="passive_only")),
        ("unsubscribe read only",lambda p:p["operations"][2].update(invocation_effect="read_only")),
        ("HTTP 404 unsupported",lambda p:p["operations"][0].update(unsupported_response={"status":404})),
        ("missing OperationNotSupported enum",lambda p:p["operations"][0]["response_context"].update(operation_not_supported_enum_allowed=False)),
        ("universal unsupported encoding",lambda p:p["operations"][0]["response_context"].update(universal_unsupported_encoding_established=True)),
        ("callback HTTP ACK",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("callback XML ACK",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback root alias",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"type":"DataAcceptedResponseStructure"})),
        ("fixed heartbeat interval",lambda p:p["tvs_semantic_review"]["heartbeat_semantics"].update(fixed_interval=30)),
        ("zero interval triggers monitoring",lambda p:p["tvs_semantic_review"]["heartbeat_semantics"].update(absent_or_zero="monitoring")),
        ("mandatory presence",lambda p:p["service_presence"].update(minimum_instances=1)),
        ("wrong route enum",lambda p:p["tvs_semantic_review"]["service_data_members"][S+".VehicleDataStructure"][2].update(type="RouteDirectionEnumeration")),
        ("optional VehicleRef",lambda p:p["tvs_semantic_review"]["service_data_members"][S+".VehicleDataStructure"][1].update(min_occurs="0")),
        ("Common PDF substitute",lambda p:p["tvs_semantic_review"].update(common_publication_is_executable_substitute=True)),
        ("rename alias",lambda p:p["tvs_semantic_review"]["literal_inventory_rename"].update(alias_allowed=True)),
        ("example support floor",lambda p:p["tvs_semantic_review"].update(example_is_unconditional_support_or_omission_rule=True)),
        ("drop TVS-004",lambda p:p["tvs_semantic_review"]["documentation_findings"].clear()),
        ("future finding scope",lambda p:p["tvs_semantic_review"]["historical_findings"].append("TVS-001")),
        ("premature navigation finding",lambda p:p["tvs_semantic_review"]["navigation_observation"].update(promoted=True)),
    ]
    for name,mutate in controls:
        trial=copy.deepcopy(data); mutate(trial["profiles"][0])
        try: verify_tvs22(trial)
        except (ValueError,ValidationError): print("OK TVS V2.2 negative control rejected:",name)
        else: raise ValueError("TVS V2.2 negative control accepted: "+name)
    require(len(controls)==53,"exact manifest control count")
    print("PASSED: TVS V2.2 13 reviewed unresolved operations; six service global/local elements; 4 GET/9 POST; 4 groups; 53 rejected manifest controls; no probes")

def test_tvs22_xml_controls():
    # Compile unchanged selected service including actual Common/Enum globals.
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX)))
    def wrap(n,body): return "<"+n+">"+body+"</"+n+">"
    def value(n,v,code=None): return wrap(n,wrap("Value",v)+(wrap("ErrorCode",code) if code else ""))
    a=value("Active","true")
    h=value("Heartbeat","PT30S")
    zero=value("Heartbeat","PT0S")
    err=value("OperationErrorMessage","test","OperationNotSupported")
    addr=value("Client-IP-Address","192.0.2.1")
    path=value("ReplyPath","/example")
    port=value("ReplyPort","1234")
    ts=value("TimeStamp","2026-12-13T12:00:00Z")
    stop=value("StopIndex","1")+value("StopRef","stop1")+"<StopName><Value>Test stop</Value><Language>en</Language></StopName><DisplayContent><LineInformation><LineRef><Value>line1</Value></LineRef></LineInformation><Destination><DestinationRef><Value>dest1</Value></DestinationRef></Destination></DisplayContent>"
    tariff=wrap("CurrentTariffStopData",ts+wrap("CurrentTariffStop",stop))
    root=S+".GetCurrentTariffStopResponse"
    retrieve=S+".RetrieveTripDataRequest"
    vehicle=S+".GetVehicleDataResponse"
    veh=ts+value("VehicleRef","vehicle1")
    tests=[
        ("empty Subscribe",wrap("SubscribeResponse",""),True),
        ("Active only",wrap("SubscribeResponse",a),True),
        ("Heartbeat only",wrap("SubscribeResponse",h),True),
        ("zero Heartbeat",wrap("SubscribeResponse",zero),True),
        ("direct error only",wrap("SubscribeResponse",err),True),
        ("full ordered sequence",wrap("SubscribeResponse",a+h+err),True),
        ("wrong sequence order",wrap("SubscribeResponse",h+a),False),
        ("duplicate Active",wrap("SubscribeResponse",a+a),False),
        ("integer Heartbeat",wrap("SubscribeResponse",value("Heartbeat","30")),False),
        ("bare Heartbeat",wrap("SubscribeResponse",wrap("Heartbeat","PT30S")),False),
        ("missing Heartbeat Value",wrap("SubscribeResponse",wrap("Heartbeat",wrap("ErrorCode","OperationNotSupported"))),False),
        ("Unsubscribe Active",wrap("UnsubscribeResponse",a),True),
        ("Unsubscribe Active and error",wrap("UnsubscribeResponse",a+err),True),
        ("empty Unsubscribe",wrap("UnsubscribeResponse",""),False),
        ("Unsubscribe error only",wrap("UnsubscribeResponse",err),False),
        ("Unsubscribe Heartbeat",wrap("UnsubscribeResponse",a+h),False),
        ("valid Subscribe request",wrap("SubscribeRequest",addr+port+path),True),
        ("valid Unsubscribe request",wrap("UnsubscribeRequest",addr),True),
        ("missing address",wrap("SubscribeRequest",path),False),
        ("PDF Reply-Path",wrap("SubscribeRequest",addr+value("Reply-Path","/example")),False),
        ("formal tariff full payload",wrap(root,tariff),True),
        ("formal tariff error",wrap(root,err),True),
        ("stale tariff root",wrap(S+".GetCurrentStopPointResponse",tariff),False),
        ("stale data wrapper",wrap(root,tariff.replace("CurrentTariffStopData","CurrentStopPointData")),False),
        ("stale nested stop",wrap(root,tariff.replace("<CurrentTariffStop>","<CurrentStopPoint>").replace("</CurrentTariffStop>","</CurrentStopPoint>")),False),
        ("both choice arms",wrap(root,tariff+err),False),
        ("empty service response",wrap(root,""),False),
        ("valid TripRef",wrap(retrieve,value("TripRef","trip1")),True),
        ("missing TripRef",wrap(retrieve,""),False),
        ("wrong StopRef",wrap(retrieve,value("StopRef","stop1")),False),
        ("valid deviation",wrap(vehicle,wrap("VehicleData",veh+wrap("RouteDeviation","onroute"))),True),
        ("wrong direction",wrap(vehicle,wrap("VehicleData",veh+wrap("RouteDeviation","Forward"))),False),
        ("invented service lifecycle root",wrap(S+".SubscribeCurrentTariffStopRequest",addr),False),
        ("field error valid not direct",wrap("SubscribeResponse",value("Active","false","OperationNotSupported")),True),
        ("negative Active valid",wrap("SubscribeResponse",value("Active","false")),True),
        ("missing error Value",wrap("SubscribeResponse",wrap("OperationErrorMessage",wrap("ErrorCode","OperationNotSupported"))),False),
    ]
    # Test-only direct path classifier; no provider verdict and no production matcher.
    def direct_report(doc):
        return schema.validate(doc) and doc.tag in ("SubscribeResponse","UnsubscribeResponse",root) and doc.findtext("OperationErrorMessage/ErrorCode")=="OperationNotSupported"
    counts=Counter()
    for name,xml,valid in tests:
        doc=etree.fromstring(xml.encode())
        require(schema.validate(doc)==valid,"XML control "+name+" "+str(schema.error_log))
        counts[valid]+=1
        print("OK TVS V2.2 XML",name,"VALID" if valid else "INVALID")
    require(len(tests)==36,"exact XML inventory")
    for name,xml,expected in [
        ("direct report",wrap("SubscribeResponse",err),True),
        ("field error",wrap("SubscribeResponse",value("Active","false","OperationNotSupported")),False),
        ("heartbeat field error",wrap("SubscribeResponse",value("Heartbeat","PT30S","OperationNotSupported")),False),
        ("negative Active",wrap("SubscribeResponse",value("Active","false")),False),
        ("invalid Unsubscribe",wrap("UnsubscribeResponse",err),False),
        ("valid Unsubscribe direct",wrap("UnsubscribeResponse",a+err),True),
        ("ordinary free text",wrap("SubscribeResponse",value("OperationErrorMessage","OperationNotSupported")),False),
        ("invalid error wrapper",wrap("SubscribeResponse",wrap("OperationErrorMessage",wrap("ErrorCode","OperationNotSupported"))),False),
    ]:
        require(direct_report(etree.fromstring(xml.encode()))==expected,"direct path control "+name)
    print("PASSED: TVS V2.2",len(tests),"XML controls",dict(counts),"; 8 test-only direct-report boundary checks; no endpoint inference or runtime matcher")

if __name__=="__main__":
    data=load(TVS22)
    verify_tvs22(data)
    test_tvs22_negative_controls(data)
    test_tvs22_xml_controls()
