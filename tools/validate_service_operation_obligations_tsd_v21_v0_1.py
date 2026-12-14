#!/usr/bin/env python3
"""Offline TSD V2.1 profile guard; special Retrieve families are not Get families.

The manifest is a reviewed snapshot, not a wire adapter or capability matcher.
Tests compile the unchanged four-file closure; temporary named-type wrappers
exist only in memory. The scoped termination fixture is not runtime logic.
"""
from pathlib import Path
from copy import deepcopy
from itertools import product
import hashlib
import json
import xml.etree.ElementTree as ET
from lxml import etree
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
TSD21, TSD21_SCHEMA, TSD21_VALIDATOR = "sdk_manifest/service_operation_obligations_tsd_v21_v0.1.json", "sdk_manifest/service_operation_obligations_tsd_v21_v0.1.schema.json", "tools/validate_service_operation_obligations_tsd_v21_v0_1.py"
S = "TrainSetDataService"
SX, CX, EX, IX = "IBIS-IP_TrainSetDataService_V2.1.xsd", "IBIS-IP_common_V2.0.xsd", "IBIS-IP_Enumerations_V2.0.xsd", "IBIS-IP_CustomerInformationService_V2.0.xsd"
BLOBS = {"IBIS-IP_TrainSetDataService_V2.1.xsd":"c2cdb73fcae265a2e4e0349ac6072e3548e36d8b","IBIS-IP_common_V2.0.xsd":"8608e3dcd665c197c34da7f6ec6af5a3758da164","IBIS-IP_Enumerations_V2.0.xsd":"27e3c183b00381d959622d13c10543123af8eef6","IBIS-IP_CustomerInformationService_V2.0.xsd":"fa8f0a51ad5f612660c9532c8557ad1ca473a908"}
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
FAMILIES = ("TripRef", "TripInformation")
VERBS = ("Retrieve", "Subscribe", "Unsubscribe")
FIELDS = ["provider","profile","service","family","provider_role","coach","client","subscription_key"]
ERRORS = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]
def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def blob(path):
    raw = (ROOT / path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def pairs(node):
    return [(e.get("name"), e.get("type")) for e in node.findall("xs:element", NS)]

def members(node, typ, compositor):
    child = node.find(f"xs:complexType[@name='{typ}']/xs:{compositor}", NS)
    require(child is not None, "exact compositor " + typ)
    return [dict(name=e.get("name"), type=e.get("type"), min_occurs=e.get("minOccurs", "1"),
                 max_occurs=e.get("maxOccurs", "1")) for e in child.findall("xs:element", NS)]

def verify_documentary_ids(reg):
    """Check exact service membership without turning a shared finding into multiple identities."""
    entries = reg["entries"]
    expected = {"TSD-005": {S}, "TSD-006": {S, "TrainSetInformationService", "TrainSetManagementService"}}
    # TSD-006 has one publication-reference identity across three services. Match
    # whole service names, not substrings or a new ID per manifestation.
    associated = [a for a in entries if S in a["service"].split(" / ")]
    require(len(associated) == len(expected) and {a["finding_id"] for a in associated} == set(expected),
            "documentary evidence IDs")
    for a in associated:
        services = a["service"].split(" / ")
        require(len(services) == len(set(services)) and set(services) == expected[a["finding_id"]],
                "exact documentary service membership")

def test_documentary_id_controls():
    reg = load("audit_registry/supplemental_documentation_findings_v0.2.json")
    verify_documentary_ids(reg)
    def entry(data, fid):
        return next(a for a in data["entries"] if a["finding_id"] == fid)
    controls = [
        ("missing shared TSD membership", lambda a: entry(a, "TSD-006").update(service="TrainSetInformationService / TrainSetManagementService")),
        ("lost shared TSI/TSM membership", lambda a: entry(a, "TSD-006").update(service=S)),
        ("substring service alias", lambda a: entry(a, "TSD-005").update(service=S+"Other")),
        ("unexpected service membership", lambda a: entry(a, "TSD-006").update(service=entry(a, "TSD-006")["service"]+" / OtherService")),
        ("duplicate identity", lambda a: a["entries"].append(deepcopy(entry(a, "TSD-006")))),
        ("unexpected TSD identity", lambda a: a["entries"].append(dict(entry(a, "TSD-005"), finding_id="TEST-EXTRA"))),
        ("duplicate service label", lambda a: entry(a, "TSD-006").update(service=entry(a, "TSD-006")["service"]+" / "+S)),
    ]
    for name, mutate in controls:
        trial = deepcopy(reg)
        mutate(trial)
        try:
            verify_documentary_ids(trial)
        except ValueError:
            print("OK TSD V2.1 documentary identity control rejected:", name)
        else:
            raise ValueError("TSD V2.1 accepted invalid documentary identity "+name)
    return len(controls)

def verify_tsd21(data):
    schema = load(TSD21_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p = data["profiles"][0]
    require(p["dependency_closure"] == BLOBS and all(blob(f) == b for f, b in BLOBS.items()), "exact closure bytes")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS), "official authority")
    x,c,e,i = [ET.parse(ROOT/f).getroot() for f in (SX,CX,EX,IX)]
    includes = lambda n: {a.get("schemaLocation") for a in n.findall("xs:include", NS)}
    require(includes(x)=={CX,EX,IX} and includes(i)=={CX,EX} and includes(c)=={EX} and not includes(e), "exact include graph")
    roots = [(S+".Retrieve"+f+s, S+".Retrieve"+f+s+"Structure") for f in FAMILIES for s in ("Request","Response")]
    group = x.find("xs:group[@name='TrainSetDataServiceOperations']/xs:sequence", NS)
    require(group is not None and pairs(group)==pairs(x)==roots, "four exact service globals and local members")
    require(not pairs(c) and not pairs(e) and len(pairs(i))==10 and all(n.startswith("CustomerInformationService.") for n,t in pairs(i)), "included CIS not TSD; Common type-only")
    for v in VERBS[1:]:
        require(members(c,v+"RequestStructure","sequence")==p["tsd_semantic_review"]["common_callback_request_members"], "generic callback only")
    for typ in ("string","NMTOKEN","boolean","int"):
        require([(a["name"],a["type"],a["min_occurs"]) for a in members(c,"IBIS-IP."+typ,"sequence")]==[("Value","xs:"+typ,"1"),("ErrorCode","ErrorCodeEnumeration","0")], "wrapper")
    require([a.get("value") for a in e.findall("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration", NS)]==ERRORS, "no OperationNotSupported")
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
        f = o["data_family"]
        rr = S+".Retrieve"+f+"Request"
        rs = S+".Retrieve"+f+"Response"
        life = v!="Retrieve"
        req,resp = rr+"Structure", v+"ResponseStructure" if life else rs+"Structure"
        require(o["documented_request_type"]==req and o["documented_response_type"]==resp, "documented types")
        require(o["request_members"]==members(x,req,"sequence") and o["response_members"]==members(c if life else x,resp,"choice" if life else "sequence"), "exact members")
        require(o["request_schema_ref"]["root"]==(None if life else rr) and o["immediate_response_schema_ref"]["root"]==(None if life else rs), "no fake wire roots")
        require(o["transport_method"]=="POST" and o["selection_parameters"]==["CoachNumber"] and o["obligation"]=="UNRESOLVED" and o["condition"] is None and not o["automatic_probe_allowed"], "no unsupported duty or probe")
        require(o["xsd_structure"]["service_group_members"]==o["xsd_structure"]["service_global_elements"]==([] if life else [rr,rs]), "service inventory")
    trip = members(c,"TripInformationStructure","sequence")
    require(trip[3]["name"]=="TimetableDelay" and trip[3]["type"]=="IBIS-IP.int" and trip[4]["max_occurs"]=="1", "selected Common field shape")
    delay = c.find("xs:complexType[@name='TripInformationStructure']/xs:sequence/xs:element[@name='TimetableDelay']",NS)
    require("Delay in seconds" in "".join(delay.itertext()), "annotation not unit validator")
    reg = load("audit_registry/supplemental_documentation_findings_v0.2.json")
    verify_documentary_ids(reg)
    fam = p["parameterized_family_model"]
    require(fam["scope_fields"]==FIELDS and not fam["ordinary_get_clauses_apply"] and not fam["universal_all_three_equality"], "separate relation")
    require([g["operations"] for g in fam["families"]]==[{v:v+f for v in VERBS} for f in FAMILIES], "exact special families")

def test_tsd21_negative_controls(data):
    controls = [
        ("wrong blob",lambda p:p["dependency_closure"].update({CX:"0"*40})),
        ("wrong authority",lambda p:p.update(xsd_authority="candidate")),
        ("wrong version",lambda p:p.update(service_version="2.2")),
        ("missing operation",lambda p:p["operations"].pop()),
        ("ordinary Get",lambda p:p["operations"][0].update(operation="GetTripRef")),
        ("invented lifecycle request",lambda p:p["operations"][1]["request_schema_ref"].update(root=S+".SubscribeTripRefRequest")),
        ("borrow Retrieve root",lambda p:p["operations"][1]["request_schema_ref"].update(root=S+".RetrieveTripRefRequest")),
        ("invented generic global",lambda p:p["operations"][1]["immediate_response_schema_ref"].update(root="SubscribeResponse")),
        ("later request binding",lambda p:p["operations"][1]["request_members"].append({"name":"Client-IP-Address"})),
        ("mandatory duty",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("probe",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("GET method",lambda p:p["operations"][0].update(transport_method="GET")),
        ("event root",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"root":"SubscribeTripRefResponse"})),
        ("callback ACK",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("heartbeat",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("outer error choice",lambda p:p["operations"][0]["response_context"].update(compositor="choice")),
        ("unsupported encoding",lambda p:p["operations"][1]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("ordinary group closure",lambda p:p["parameterized_family_model"].update(ordinary_get_clauses_apply=True)),
        ("all three equality",lambda p:p["parameterized_family_model"].update(universal_all_three_equality=True)),
        ("missing coach scope",lambda p:p["parameterized_family_model"]["scope_fields"].remove("coach")),
        ("mandatory both",lambda p:p["parameterized_family_model"]["alternative_retrieve"].update(both_required=True)),
        ("exclusive alternatives",lambda p:p["parameterized_family_model"]["alternative_retrieve"].update(exclusive_or=True)),
        ("unit conversion",lambda p:p["tsd_semantic_review"].update(unit_conversion_allowed=True)),
        ("drop source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
    ]
    for name,mutate in controls:
        trial = deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_tsd21(trial)
        except (ValueError,ValidationError): print("OK TSD V2.1 negative control rejected:",name)
        else: raise ValueError("TSD V2.1 accepted invalid "+name)
    return len(controls) + test_documentary_id_controls()

def test_tsd21_xml_controls():
    schema = etree.XMLSchema(etree.parse(str(ROOT/SX)))
    # Test-only types: in-memory schema with the original selected closure.
    wrapper = '<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"><xs:include schemaLocation="'+SX+'"/>'
    wrapper += "".join('<xs:element name="Test'+v+s+'" type="'+v+s+'Structure"/>' for v in VERBS[1:] for s in ("Request","Response"))
    typed = etree.XMLSchema(etree.fromstring((wrapper+"</xs:schema>").encode(), base_url=(ROOT/"test-only.xsd").as_uri()))
    def tag(n,b): return "<"+n+">"+b+"</"+n+">"
    def val(n,v): return tag(n,tag("Value",v))
    coach = val("CoachNumber","coach-2")
    ip = val("Client-IP-Address","192.0.2.1")
    err = val("OperationErrorMessage","test")
    active = val("Active","true")
    stop = val("StopIndex","1")+val("StopRef","stop1")+'<StopName><Value>Test</Value><Language>en</Language></StopName><DisplayContent><LineInformation><LineRef><Value>line1</Value></LineRef></LineInformation><Destination><DestinationRef><Value>dest1</Value></DestinationRef></Destination></DisplayContent>'
    cases=[]
    for f in FAMILIES:
        req,resp = S+".Retrieve"+f+"Request",S+".Retrieve"+f+"Response"
        body = val("TripRef","trip1") if f=="TripRef" else tag("TripInformation",val("TripRef","trip1")+tag("StopSequence",tag("StopPoint",stop)*2)+val("TimetableDelay","-20"))
        for root,b,ok in [(req,coach,True),(req,"",False),(req,ip+coach,False),(resp,body,True),(resp,"",False),(resp,err,False),(resp,body+err,False)]:
            cases.append((schema,tag(root,b),ok))
        for v in VERBS[1:]:
            cases.extend([(schema,tag(S+"."+v+f+"Request",coach),False),(schema,tag(S+"."+v+f+"Response",active),False)])
    for v in VERBS[1:]:
        cases.extend([(typed,tag("Test"+v+"Request",ip),True),(typed,tag("Test"+v+"Request",ip+coach),False),(typed,tag("Test"+v+"Response",active),True),(typed,tag("Test"+v+"Response",err),True),(typed,tag("Test"+v+"Response",active+err),False),(typed,tag("Test"+v+"Response",""),False),(typed,tag("Test"+v+"Response",active+val("Heartbeat","PT30S")),False),(schema,tag(v+"Response",active),False)])
    for check,xml,expected in cases:
        require(check.validate(etree.fromstring(xml.encode()))==expected,"XML control "+xml[:140])
    return len(cases)

def fixture_termination(target, observations, applicable):
    """Synthetic evidence only: independent, exact scope and explicit applicability."""
    values = {a["established"] for a in observations if a.get("origin")=="independent"
              and type(a.get("established")) is bool and all(a.get(k)==target[k] for k in FIELDS)}
    observed = next(iter(values)) if len(values)==1 else None
    status = "CONFLICT" if len(values)>1 else "UNKNOWN" if not values else "OBSERVED"
    return dict(observation=observed, state=status,
                termination_required=applicable is True and observed is True and status=="OBSERVED",
                manufacturer_verdict=None)

def test_tsd21_scoped_controls():
    target = dict(zip(FIELDS,("provider-A","xsd:TrainSetDataService@2.1:official",S,"TripRef","master","coach-A","client-A","fixture-subscription")))
    evidence = dict(target,origin="independent",established=True)
    count=0
    for applicable, observed in product((True,False,None),(True,False,None)):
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
    return count

def main():
    data=load(TSD21)
    verify_tsd21(data)
    n=test_tsd21_negative_controls(data)
    x=test_tsd21_xml_controls()
    f=test_tsd21_scoped_controls()
    print(f"PASSED TSD V2.1 standalone: 6 reviewed unresolved operations, 2 separate parameterized families, {n} negative controls, {x} XML controls, {f} scoped fixtures; zero probes")

if __name__=="__main__":
    main()
