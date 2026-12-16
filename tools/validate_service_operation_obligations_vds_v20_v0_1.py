#!/usr/bin/env python3
"""Independent VDS V2.0 audit and synthetic XML regressions; no network probes.

The exact official three-file closure determines XML validity. Test-only
lifecycle wrappers expose existing Common types, not new wire roots.
"""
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
MANIFEST = ROOT / "sdk_manifest/service_operation_obligations_vds_v20_v0.1.json"
SCHEMA = ROOT / "sdk_manifest/service_operation_obligations_vds_v20_v0.1.schema.json"
S = "VideoDisplayService"
SX = "IBIS-IP_VideoDisplayService_V2.0.xsd"
C = "IBIS-IP_common_V2.0.xsd"
E = "IBIS-IP_Enumerations_V2.0.xsd"
BLOBS = {SX: "fcfdadd3b62a584370cae326004050b4dc832e23",
         C: "8608e3dcd665c197c34da7f6ec6af5a3758da164",
         E: "27e3c183b00381d959622d13c10543123af8eef6"}
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
NAMES = ("ListViewCapabilities", "SetVideoView", "SetNextViewIndex",
         "GetDisplayState", "SubscribeDisplayState", "UnsubscribeDisplayState")
CHOICES = {
    "ListViewCapabilitiesResponse": [("ViewID", "IBIS-IP.int", "1"), ("ViewName", "IBIS-IP.string", "1"), ("ViewType", "VideoViewEnumeration", "1")],
    "SetVideoViewRequest": [("ViewID", "IBIS-IP.int", "1"), ("Timeout", "IBIS-IP.duration", "1")],
    "SetVideoViewResponse": [("State", "VideoDisplayStateEnumeration", "1"), ("CurrentViewID", "IBIS-IP.int", "1"), ("OperationErrorMessage", "IBIS-IP.string", "0")],
    "SetNextViewIndexResponse": [("State", "VideoDisplayStateEnumeration", "1"), ("OperationErrorMessage", "IBIS-IP.string", "0")],
    "GetDisplayStateResponse": [("State", "VideoDisplayStateEnumeration", "1"), ("CurrentViewID", "IBIS-IP.int", "1"), ("OperationErrorMessage", "IBIS-IP.string", "0")],
}
ENUMS = {
    "VideoViewEnumeration": ["Single", "Dual", "Quad", "1plus5", "1plus7", "Nona", "Black", "Sequence"],
    "VideoDisplayStateEnumeration": ["On", "Off", "InvalidViewID", "InvalidOperation", "NetworkError", "NoSync"],
    "ErrorCodeEnumeration": ["DataEstimated", "FaultData", "NoScheduleDataAvailable", "DeviceMissing", "NoServiceResponse", "ImportantDataNotAvailable", "DataNotValid"],
}

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def parsed(path):
    # No DTD resolution or network access for these pinned local documents.
    return etree.parse(str(path), etree.XMLParser(resolve_entities=False, no_network=True))

def member_tuples(node, compositor):
    model = node.find("xs:" + compositor, NS)
    require(model is not None, "missing " + compositor)
    return [(e.get("name"), e.get("type"), e.get("minOccurs", "1"))
            for e in model.findall("xs:element", NS)
            if e.get("maxOccurs", "1") == "1"]

def verify_vds20(data):
    """Check strict inventory, exact source pins and executable declarations."""
    Draft202012Validator(load(SCHEMA)).validate(data)
    p = data["profiles"][0]
    sem = p["vds_semantic_review"]
    require(p["dependency_closure"] == BLOBS, "exact closure")
    for filename, sha in BLOBS.items():
        require(blob(ROOT / filename) == sha, "blob mismatch: " + filename)
    service, common, enums = (parsed(ROOT / n).getroot() for n in (SX, C, E))
    pairs = [(S + "." + n, S + "." + n + "Structure") for n in CHOICES]
    actual = [(e.get("name"), e.get("type")) for e in service.findall("xs:element", NS)]
    local = [(e.get("name"), e.get("type")) for e in service.findall("xs:group/xs:sequence/xs:element", NS)]
    require(actual == local == pairs, "five exact service global and local declarations")
    require(sem["selected_service_global_pairs"] == sem["selected_service_group_pairs"] == [list(x) for x in pairs], "manifest root inventory")
    require(not common.findall("xs:element", NS) and not enums.findall("xs:element", NS), "no Common/Enums globals")
    require([e.get("schemaLocation") for e in service.findall("xs:include", NS)] == [C, E], "exact service includes")
    for name, expected in CHOICES.items():
        typ = service.find(f"xs:complexType[@name='{S}.{name}Structure']", NS)
        require(typ is not None and member_tuples(typ, "choice") == expected, "exact choice: " + name)
        require([(m["name"], m["type"], m["min_occurs"]) for m in sem["service_choices"][name]] == expected, "manifest choice")
    for name, expected in ENUMS.items():
        owner = enums if name == "ErrorCodeEnumeration" else service
        actual = [x.get("value") for x in owner.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration", NS)]
        require(actual == expected, "exact enum " + name)
    for verb in ("Subscribe", "Unsubscribe"):
        for suffix, comp, expected in (
            ("Request", "sequence", [("Client-IP-Address", "IBIS-IP.string", "1"), ("ReplyPort", "IBIS-IP.int", "0"), ("ReplyPath", "IBIS-IP.string", "0")]),
            ("Response", "choice", [("Active", "IBIS-IP.boolean", "1"), ("OperationErrorMessage", "IBIS-IP.string", "1")])):
            typ = common.find(f"xs:complexType[@name='{verb}{suffix}Structure']", NS)
            require(typ is not None and member_tuples(typ, comp) == expected, "generic type-only " + verb + suffix)
    ops = p["operations"]
    require(tuple(o["operation"] for o in ops) == NAMES, "exact operations")
    require([o["transport_method"] for o in ops] == ["GET","POST","GET","GET","POST","POST"], "historical transport")
    require(all(o["obligation"] == "UNRESOLVED" and o["condition"] is None and not o["automatic_probe_allowed"] for o in ops), "no invented duty or probe")
    require(ops[2]["invocation_effect"] == "view_state_change" and ops[2]["probe_policy"] == "explicit_opt_in_required", "bodyless control is not a safe query")
    require([o["operation"] for o in ops if o["data_family"] == "DisplayState"] == list(NAMES[3:]), "single ordinary family")
    require(all(o["request_schema_ref"]["root"] is None and o["immediate_response_schema_ref"]["root"] is None for o in ops[4:]), "no lifecycle global")
    require(ops[4]["callback_context"]["payload_schema_ref"] is None and ops[4]["callback_context"]["http_ack_requirement"] == ops[4]["callback_context"]["xml_ack_requirement"] == "UNRESOLVED", "no callback binding")
    pins = {x["source_id"]: x["expected_sha256"] for x in load(ROOT / "audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_locs(value):
        if isinstance(value, dict):
            if {"source_id", "sha256", "printed_pages"} <= value.keys():
                require(pins.get(value["source_id"]) == value["sha256"] and all(n > 0 for n in value["printed_pages"]), "source pin")
            for child in value.values():
                check_locs(child)
        elif isinstance(value, list):
            for child in value:
                check_locs(child)
    check_locs(data)
    require((ROOT / p["normative_scope_review"]["source_review"]).is_file(), "tracked source report")
    return p

def test_vds20_negative_controls(data):
    """Reject unsupported obligation, transport, root and capability promotions."""
    tests = [
        ("missing operation", lambda p: p["operations"].pop()),
        ("duplicate operation", lambda p: p["operations"].append(p["operations"][0])),
        ("wrong dependency", lambda p: p["dependency_closure"].update({C: "0"*40})),
        ("wrong authority", lambda p: p.update(xsd_authority="candidate")),
        ("wrong source pin", lambda p: p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("mandatory duty", lambda p: p["operations"][0].update(obligation="MANDATORY")),
        ("optional duty", lambda p: p["operations"][1].update(obligation="OPTIONAL")),
        ("automatic read probe", lambda p: p["operations"][0].update(automatic_probe_allowed=True)),
        ("automatic control probe", lambda p: p["operations"][2].update(automatic_probe_allowed=True)),
        ("bodyless control read-only", lambda p: p["operations"][2].update(invocation_effect="read_only")),
        ("invented POST method", lambda p: p["operations"][2].update(transport_method="POST")),
        ("invented request", lambda p: p["operations"][2].update(request_schema_ref={"root":"SetNextViewIndexRequest"})),
        ("Get request alias", lambda p: p["operations"][3]["xsd_structure"].update(get_request_default_anytype=True)),
        ("List is family peer", lambda p: p["operations"][0].update(data_family="DisplayState")),
        ("control is family peer", lambda p: p["operations"][1].update(data_family="DisplayState")),
        ("group unconditional", lambda p: p["operations"][3]["normative_review"].update(group_application="unconditional")),
        ("self-proving condition", lambda p: p["normative_scope_review"].update(condition_evidence_must_be_independent=False)),
        ("fault on unknown", lambda p: p["normative_scope_review"].update(false_or_unknown_condition_fault_allowed=True)),
        ("qualified lifecycle root", lambda p: p["operations"][4]["request_schema_ref"].update(root=S+".SubscribeDisplayStateRequest")),
        ("generic wire root", lambda p: p["operations"][5]["immediate_response_schema_ref"].update(root="UnsubscribeResponse")),
        ("sequence instead of choice", lambda p: p["operations"][1]["response_context"].update(compositor="sequence")),
        ("mandatory error branch", lambda p: p["vds_semantic_review"]["service_choices"]["SetVideoViewResponse"][2].update(min_occurs="1")),
        ("no empty response", lambda p: p["vds_semantic_review"]["empty_response_roots"].pop()),
        ("unsupported enum", lambda p: p["operations"][4]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("InvalidOperation as unsupported", lambda p: p["operations"][1].update(unsupported_response={"state":"InvalidOperation"})),
        ("invented callback HTTP ACK", lambda p: p["operations"][4]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("invented callback XML ACK", lambda p: p["operations"][4]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("invented callback QName", lambda p: p["operations"][4]["callback_context"].update(payload_schema_ref={"root":"DataAcceptedResponse"})),
        ("heartbeat import", lambda p: p["operations"][4]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("UDP binding inferred", lambda p: p["vds_semantic_review"].update(udp_status_binding="MANDATORY")),
        ("runtime promotion", lambda p: p["vds_semantic_review"].update(supplemental_runtime_consumption=True)),
        ("minimum deployment", lambda p: p["service_presence"].update(minimum_instances=1)),
    ]
    for name, mutate in tests:
        trial = copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try:
            verify_vds20(trial)
        except (ValueError, ValidationError):
            print("OK VDS V2.0 negative control rejected:", name)
        else:
            raise ValueError("unexpected accepted mutation: " + name)
    return len(tests)

def test_vds20_xml():
    """Exercise exact choice branches and historical lifecycle boundaries."""
    schema = etree.XMLSchema(parsed(ROOT / SX))
    outcomes = []
    def check(selected, root, body, expected, label):
        node = etree.fromstring(f"<{root}>{body}</{root}>".encode(), etree.XMLParser(resolve_entities=False, no_network=True))
        require(selected.validate(node) == expected, label + ": " + str(selected.error_log.last_error))
        outcomes.append(expected)
        print("OK VDS V2.0 XML", label, "valid" if expected else "invalid")
    values = {
        "ViewID":"<ViewID><Value>1</Value></ViewID>",
        "ViewName":"<ViewName><Value>view</Value></ViewName>",
        "ViewType":"<ViewType>Single</ViewType>",
        "Timeout":"<Timeout><Value>PT5S</Value></Timeout>",
        "State":"<State>On</State>",
        "CurrentViewID":"<CurrentViewID><Value>1</Value></CurrentViewID>",
        "OperationErrorMessage":"<OperationErrorMessage><Value>error</Value><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>",
    }
    # Every singleton and every ordered pair are independently exercised;
    # empty response is valid only where the actual error alternative is optional.
    for name, members in CHOICES.items():
        root = S + "." + name
        keys = [x[0] for x in members]
        for k in keys:
            check(schema, root, values[k], True, name + " single " + k)
        check(schema, root, "", any(x[2] == "0" for x in members), name + " empty")
        for a in keys:
            for b in keys:
                check(schema, root, values[a]+values[b], False, name + " pair " + a + "/" + b)
        check(schema, root, "<Unknown/>", False, name + " unknown")
    for v in ENUMS["VideoViewEnumeration"]:
        check(schema,S+".ListViewCapabilitiesResponse",f"<ViewType>{v}</ViewType>",True,"view enum "+v)
    for v in ENUMS["VideoDisplayStateEnumeration"]:
        check(schema,S+".GetDisplayStateResponse",f"<State>{v}</State>",True,"state enum "+v)
    for root, body in [
        ("ListViewCapabilitiesResponse","<ViewType>Unknown</ViewType>"),
        ("ListViewCapabilitiesResponse","<ViewID>1</ViewID>"),
        ("SetVideoViewRequest","<Timeout><Value>5</Value></Timeout>"),
        ("GetDisplayStateResponse","<State>OperationNotSupported</State>"),
        ("GetDisplayStateResponse","<CurrentViewID><Value>bad</Value></CurrentViewID>"),
        ("SetVideoViewResponse","<OperationErrorMessage><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>"),
        ("SetNextViewIndexResponse",values["OperationErrorMessage"].replace("DataNotValid","OperationNotSupported")),
        ("GetDisplayStateResponse",values["OperationErrorMessage"].replace("DataNotValid","OperationNotSupported")),
        ("ListViewCapabilitiesResponse",values["OperationErrorMessage"]),
    ]:
        check(schema,S+"."+root,body,False,root+" invalid content "+body)
    ip = "<Client-IP-Address><Value>192.0.2.2</Value></Client-IP-Address>"
    optional = "<ReplyPort><Value>8080</Value></ReplyPort><ReplyPath><Value>/callback</Value></ReplyPath>"
    active = "<Active><Value>true</Value></Active>"
    err = values["OperationErrorMessage"]
    with tempfile.TemporaryDirectory(prefix="vds20_") as folder:
        folder = Path(folder)
        for name in BLOBS:
            shutil.copyfile(ROOT / name, folder / name)
        test_xsd = folder / "test_types.xsd"
        roots = "".join(f'<xs:element name="Test{v}{k}" type="{v}{k}Structure"/>' for v in ("Subscribe","Unsubscribe") for k in ("Request","Response"))
        test_xsd.write_text('<xs:schema xmlns:xs="'+NS["xs"]+'"><xs:include schemaLocation="'+SX+'"/>'+roots+'</xs:schema>',encoding="utf-8")
        typed = etree.XMLSchema(parsed(test_xsd))
        for verb in ("Subscribe","Unsubscribe"):
            for name, body in [(verb+"Request",ip),(verb+"Response",active),(S+"."+verb+"DisplayStateRequest",ip),(S+"."+verb+"DisplayStateResponse",active)]:
                check(schema,name,body,False,"absent wire root "+name)
            for label, body, valid in [("IP",ip,True),("full fields",ip+optional,True),("missing IP",optional,False),("Reply-Path alias",ip+optional.replace("ReplyPath","Reply-Path"),False),("extra parameter",ip+values["ViewID"],False)]:
                check(typed,"Test"+verb+"Request",body,valid,verb+" "+label)
            for label, body, valid in [("active",active,True),("error",err,True),("both",active+err,False),("empty","",False),("Heartbeat",active+"<Heartbeat>PT10S</Heartbeat>",False),("unsupported enum",err.replace("DataNotValid","OperationNotSupported"),False),("missing Value","<OperationErrorMessage><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>",False)]:
                check(typed,"Test"+verb+"Response",body,valid,verb+" "+label)
    for name in ("ListViewCapabilitiesRequest","SetNextViewIndexRequest","GetDisplayStateRequest","DisplayStateNotification","DataAcceptedResponse"):
        check(schema,S+"."+name,"",False,"absent service root "+name)
    check(schema,"DataAcceptedResponse","",False,"Common type is not global receipt root")
    return sum(outcomes), len(outcomes)-sum(outcomes)

if __name__ == "__main__":
    data = load(MANIFEST)
    verify_vds20(data)
    negatives = test_vds20_negative_controls(data)
    valid, invalid = test_vds20_xml()
    print(f"PASSED: VDS V2.0 6 reviewed unresolved operations; five globals and local group members; one ordinary family; {negatives} rejected manifest controls; {valid} valid/{invalid} invalid XML controls; zero probes")
