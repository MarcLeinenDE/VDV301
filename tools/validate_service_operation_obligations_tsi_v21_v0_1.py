#!/usr/bin/env python3
"""Independent TSI V2.1 operation audit and synthetic XML controls; no probes.

Use the official mixed-version three-file closure. Generic lifecycle types
are exposed only by temporary test roots, never by production root aliases.
"""
from pathlib import Path
import copy
import hashlib
import json
import shutil
import tempfile
import xml.etree.ElementTree as ET
from lxml import etree
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
TSI21 = "sdk_manifest/service_operation_obligations_tsi_v21_v0.1.json"
TSI21_SCHEMA = "sdk_manifest/service_operation_obligations_tsi_v21_v0.1.schema.json"
TSI21_VALIDATOR = "tools/validate_service_operation_obligations_tsi_v21_v0_1.py"
S = "TrainSetInformationService"
SX, CX, EX = "IBIS-IP_TrainSetInformationService_V2.1.xsd", "IBIS-IP_common_V2.0.xsd", "IBIS-IP_Enumerations_V2.0.xsd"
BLOBS = {"IBIS-IP_TrainSetInformationService_V2.1.xsd":"897f373e31b76aa23d8bc206854b042524e4c102","IBIS-IP_common_V2.0.xsd":"8608e3dcd665c197c34da7f6ec6af5a3758da164","IBIS-IP_Enumerations_V2.0.xsd":"27e3c183b00381d959622d13c10543123af8eef6"}
R, T = S + ".GetTrainSetCompositionResponse", S + ".GetTrainSetCompositionResponseStructure"
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
NAMES = ("GetTrainSetComposition", "SubscribeTrainSetComposition", "UnsubscribeTrainSetComposition")
SOURCE_IDS = {"TRAINSET_V2.1", "VDV301-2_BASE_V2.0", "COMMON_V1.0", "COMMON_V2.0"}
ERROR_CODES = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]
COUPLED = ["None", "A", "B", "A+B"]
STATES = ["Master", "Slave", "Neutral", "Unknown"]


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def blob(path):
    raw = (ROOT / path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def members(root, typename, compositor):
    node = root.find(f"xs:complexType[@name='{typename}']/xs:{compositor}", NS)
    require(node is not None, "missing exact compositor " + typename)
    return [{"name": e.get("name"), "type": e.get("type"),
             "min_occurs": e.get("minOccurs", "1"), "max_occurs": e.get("maxOccurs", "1")}
            for e in node.findall("xs:element", NS)]


def pairlist(node):
    return [(e.get("name"), e.get("type")) for e in node.findall("xs:element", NS)]


def ref(typename, root=None):
    if typename is None:
        return None
    return dict(filename=SX if root else CX, root=root, type=typename,
                declaration_scope="service_global_element" if root else "common_type_only")


def enum(root, name):
    return [n.get("value") for n in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration", NS)]


def verify_tsi21(data):
    schema = load(TSI21_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p = data["profiles"][0]
    require(p["profile_id"] == "xsd:TrainSetInformationService@2.1:official"
            and p["dependency_closure"] == BLOBS, "exact authority profile")
    require(all(blob(f) == digest for f, digest in BLOBS.items()), "exact closure blob identity")
    authority = load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]
    require(all(f in authority["official"] for f in BLOBS), "official closure classification")
    x, c, e = (ET.parse(ROOT / f).getroot() for f in (SX, CX, EX))
    require({n.get("schemaLocation") for n in x.findall("xs:include", NS)} == {CX}
            and {n.get("schemaLocation") for n in c.findall("xs:include", NS)} == {EX}
            and not e.findall("xs:include", NS), "exact include closure")
    g = x.find("xs:group[@name='TrainSetInformationServiceOperations']/xs:sequence", NS)
    require(g is not None and pairlist(g) == pairlist(x) == [(R, T)], "one global and one local response")
    require(not pairlist(c) and not pairlist(e), "no generic or enum global root in selected closure")
    require(enum(x, "CoupledSideEnumeration") == COUPLED and enum(x, "CoachStateEnumeration") == STATES
            and enum(e, "ErrorCodeEnumeration") == ERROR_CODES, "exact enum lexemes")
    for typ, primitive in (("string", "string"), ("boolean", "boolean"), ("int", "int")):
        require([(a["name"], a["type"], a["min_occurs"], a["max_occurs"])
                 for a in members(c, "IBIS-IP." + typ, "sequence")]
                == [("Value", "xs:" + primitive, "1", "1"),
                    ("ErrorCode", "ErrorCodeEnumeration", "0", "1")], "exact wrapper " + typ)
    require(c.find("xs:complexType[@name='DataAcceptedResponseStructure']", NS) is not None,
            "receipt type exists but no root/transport binding inferred")
    pins = {z["source_id"]: z["expected_sha256"] for z in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}

    def check_locs(value):
        if isinstance(value, dict):
            if {"source_id", "sha256", "printed_pages", "section", "table"} <= set(value):
                require(value["source_id"] in SOURCE_IDS and value["sha256"] == pins[value["source_id"]],
                        "exact original source pin")
                require(value["printed_pages"] and all(type(n) is int and n > 0 for n in value["printed_pages"]),
                        "visible page locator")
            else:
                for v in value.values():
                    check_locs(v)
        elif isinstance(value, list):
            for v in value:
                check_locs(v)

    check_locs(p)
    require(p["document_source_ids"] == ["TRAINSET_V2.1"]
            and p["supplemental_source_ids"] == ["VDV301-2_BASE_V2.0", "COMMON_V1.0", "COMMON_V2.0"],
            "source versus closure distinction")
    require([o["operation"] for o in p["operations"]] == list(NAMES), "three documented operations")
    scope = p["normative_scope_review"]
    require(scope["selected_dependency_version"] == "2.0"
            and scope["partial_service_and_operation_implementation_explicitly_permitted"]
            and scope["alternative_composition_solutions_explicitly_permitted"]
            and not scope["universal_per_device_presence_inferred"]
            and scope["publication_network"] == "coach_ip_network"
            and not scope["discovery_publication"]["trainset_coach_suffix_required"],
            "coach network, partial implementation and alternatives")
    require(p["service_presence"]["minimum_instances"] is None
            and p["service_presence"]["maximum_instances"] is None
            and p["service_presence"]["obligation"] == "UNRESOLVED", "no provider floor")
    review = p["tsi_semantic_review"]
    require(review["selected_service_global_pairs"] == review["selected_service_group_pairs"] == [[R, T]]
            and review["closure_global_count"] == 1 and review["common_global_count"] == review["enum_global_count"] == 0,
            "full closure inventory, not operation count")
    fields = members(x, T, "sequence")
    require(fields == review["coach_fields"], "exact flat coach structure")
    require([(a["name"], a["min_occurs"], a["max_occurs"]) for a in fields]
            == [("CoachType", "0", "1"), ("CoachNumber", "1", "1"), ("FrontCabin", "1", "1"),
                ("RearCabin", "1", "1"), ("CoachPositionInTrainSet", "1", "1"),
                ("CoupledSide", "0", "1"), ("CoachState", "1", "1")], "cardinality and field order")
    require(x.find(f"xs:complexType[@name='{T}']/xs:sequence", NS).get("maxOccurs", "1") == "1"
            and review["documented_multiple_coach_records"] and not review["selected_repeatable_coach_wrapper"],
            "TSI-001 distinct from CoupledSide optionality")
    require(review["coupled_side_values"] == COUPLED and review["coach_state_values"] == STATES
            and review["selected_error_codes"] == ERROR_CODES, "manifest exact enumerations")
    require(not review["position_positive_constraint_in_xsd"] and not review["cabin_name_enum_in_xsd"],
            "annotation is not XSD restriction")
    require(review["response_convention_attribution"] == "UNRESOLVED"
            and not review["callback_receipt_inferred"] and not review["supplemental_runtime_consumption"],
            "no unsupported response or supplemental runtime activation")

    for i, o in enumerate(p["operations"]):
        verb = ("Get", "Subscribe", "Unsubscribe")[i]
        life = i != 0
        request = verb + "RequestStructure" if life else None
        response = verb + "ResponseStructure" if life else T
        require(o["request_schema_ref"] == ref(request)
                and o["immediate_response_schema_ref"] == ref(response, None if life else R),
                "exact context, no invented lifecycle wire root")
        require(o["documented_request_type"] == request and o["documented_response_type"] == response,
                "normalized documented type reference")
        actual_roots = [] if life else [R]
        require(o["xsd_structure"] == dict(service_group_members=actual_roots,
                service_global_elements=actual_roots, common_types=[request, response] if life else [],
                get_request_default_anytype=False), "no inferred root or GET anyType")
        require(o["request_members"] == (members(c, request, "sequence") if life else [])
                and o["response_members"] == (members(c, response, "choice") if life else fields),
                "exact operation member declaration")
        require(o["transport_method"] == ("POST" if life else "GET") and o["data_family"] == "TrainSetComposition",
                "ordinary family, no Retrieve parameters")
        require(o["selection_parameters"] == [] and o["literal_inventory_name"] == NAMES[i],
                "literal operation and no selection parameters")
        inv, detail = o["inventory_locator"], o["detail_locator"]
        require(inv == dict(source_id="TRAINSET_V2.1", sha256=pins["TRAINSET_V2.1"],
                            printed_pages=[24], section="4.5", table=None), "actual unnumbered inventory")
        pages, section = (([24, 25], "4.5.1.1–4.5.1.2"), ([25], "4.5.2"), ([25], "4.5.3"))[i]
        require(detail == dict(source_id="TRAINSET_V2.1", sha256=pins["TRAINSET_V2.1"],
                               printed_pages=pages, section=section, table=None), "actual detail body")
        require(inv in o["obligation_evidence"] and detail in o["obligation_evidence"], "operation evidence")
        require(o["obligation"] == "UNRESOLVED" and o["condition"] is None
                and o["review_state"] == "obligation_reviewed_unresolved", "no unconditional endpoint duty")
        nr = o["normative_review"]
        require(nr["independent_baseline"] == "UNRESOLVED"
                and nr["group_application"] == "conditional_shared_model_only"
                and not nr["client_invocation_duty_established"] and not nr["condition_false_or_unknown_fault_allowed"],
                "conditional ordinary family boundary")
        require(o["invocation_effect"] == ("read_only", "subscription_create", "subscription_remove")[i]
                and o["probe_policy"] == ("explicit_opt_in_required" if life else "passive_only")
                and not o["automatic_probe_allowed"], "no probes and lifecycle side effects")
        require(o["unsupported_response"] is None, "no universal unsupported matcher")
        require(o["response_context"] == dict(compositor="choice" if life else "sequence",
                operation_error_path="OperationErrorMessage/ErrorCode" if life else None,
                mandatory_value_in_error_wrapper=life, operation_not_supported_enum_allowed=False,
                universal_unsupported_encoding_established=False, data_accepted_error_path=None,
                documented_missing_availability_code=None, unsupported_representation_state="UNRESOLVED"),
                "separate flat data and generic ACK response contexts")
        cb = o["callback_context"]
        if i == 1:
            require(cb["change_notification_documented"] and cb["payload_schema_ref"] is None
                    and cb["http_ack_requirement"] == cb["xml_ack_requirement"] == cb["delivery_interval"] == "UNRESOLVED"
                    and cb["heartbeat_member_in_immediate_response"] is False, "no inferred receipt or heartbeat")
        else:
            require(cb is None, "callback only in subscribe context")

    for verb in ("Subscribe", "Unsubscribe"):
        require([(a["name"], a["type"], a["min_occurs"], a["max_occurs"])
                 for a in members(c, verb + "RequestStructure", "sequence")]
                == [("Client-IP-Address", "IBIS-IP.string", "1", "1"),
                    ("ReplyPort", "IBIS-IP.int", "0", "1"), ("ReplyPath", "IBIS-IP.string", "0", "1")],
                "exact generic request")
        require([(a["name"], a["type"], a["min_occurs"], a["max_occurs"])
                 for a in members(c, verb + "ResponseStructure", "choice")]
                == [("Active", "IBIS-IP.boolean", "1", "1"),
                    ("OperationErrorMessage", "IBIS-IP.string", "1", "1")],
                "exact choice, no heartbeat")
    supplemental = load("audit_registry/supplemental_findings_v0.1.json")["entries"]
    finding = [a for a in supplemental if a["finding_id"] == "DRTRAINSET-002"]
    require(len(finding) == 1 and finding[0]["state"] == "executable_confirmed"
            and finding[0]["sdk_disposition"]["activation_class"] == "no_runtime_diagnostic"
            and not finding[0]["sdk_disposition"]["active_sdk_consumption"], "CoupledSide documentation context only")
    require(data["counts"] == dict(profiles=1, inventories_verified=1, operations_recorded=3,
            obligations_terminal=0, obligations_unresolved=3, automatic_probes_allowed=0, obligations_reviewed=3),
            "exact standalone counts")


def test_tsi21_negative_controls(data):
    controls = [
        ("wrong dependency", lambda p: p["dependency_closure"].update({CX: "0" * 40})),
        ("candidate authority", lambda p: p.update(xsd_authority="candidate")),
        ("later version", lambda p: p.update(service_version="2.2")),
        ("missing operation", lambda p: p["operations"].pop()),
        ("duplicate operation", lambda p: p["operations"][1].update(operation=NAMES[0])),
        ("invented Get request root", lambda p: p["operations"][0].update(request_schema_ref={"root": S + ".GetTrainSetCompositionRequest"})),
        ("Get anyType", lambda p: p["operations"][0]["xsd_structure"].update(get_request_default_anytype=True)),
        ("generic subscribe wire root", lambda p: p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest")),
        ("invented service subscribe local", lambda p: p["operations"][1]["xsd_structure"]["service_group_members"].append(S + ".SubscribeTrainSetCompositionRequest")),
        ("wrong unsubscribe type", lambda p: p["operations"][2]["immediate_response_schema_ref"].update(type="SubscribeResponseStructure")),
        ("Reply-Path alias", lambda p: p["operations"][1]["request_members"][2].update(name="Reply-Path")),
        ("optional client address", lambda p: p["operations"][1]["request_members"][0].update(min_occurs="0")),
        ("mandatory CoupledSide", lambda p: p["operations"][0]["response_members"][5].update(min_occurs="1")),
        ("later wrapper", lambda p: p["operations"][0]["response_members"].insert(0, {"name": "SingleCoach"})),
        ("invented Get error branch", lambda p: p["operations"][0]["response_context"].update(operation_error_path="OperationErrorMessage/ErrorCode")),
        ("Get POST", lambda p: p["operations"][0].update(transport_method="POST")),
        ("invented table", lambda p: p["operations"][0]["inventory_locator"].update(table="Table 1")),
        ("wrong source pin", lambda p: p["operations"][0]["inventory_locator"].update(sha256="0" * 64)),
        ("mandatory Get", lambda p: p["operations"][0].update(obligation="MANDATORY")),
        ("optional Subscribe", lambda p: p["operations"][1].update(obligation="OPTIONAL")),
        ("group unconditional", lambda p: p["operations"][1]["normative_review"].update(group_application="unconditional")),
        ("auto query", lambda p: p["operations"][0].update(automatic_probe_allowed=True)),
        ("subscribe passive", lambda p: p["operations"][1].update(probe_policy="passive_only")),
        ("unsubscribe read only", lambda p: p["operations"][2].update(invocation_effect="read_only")),
        ("HTTP 404 unsupported", lambda p: p["operations"][0].update(unsupported_response={"status": 404})),
        ("OperationNotSupported enum", lambda p: p["operations"][1]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("callback HTTP ACK", lambda p: p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("callback XML ACK", lambda p: p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback root alias", lambda p: p["operations"][1]["callback_context"].update(payload_schema_ref={"type": "DataAcceptedResponseStructure"})),
        ("Heartbeat injection", lambda p: p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("mandatory presence", lambda p: p["service_presence"].update(minimum_instances=1)),
        ("wrong publication network", lambda p: p["normative_scope_review"].update(publication_network="trainset_ip_network")),
        ("CoachX suffix", lambda p: p["normative_scope_review"]["discovery_publication"].update(trainset_coach_suffix_required=True)),
        ("cited Common substitution", lambda p: p["tsi_semantic_review"].update(common_publication_is_executable_substitute=True)),
        ("partial implementation removed", lambda p: p["normative_scope_review"].update(partial_service_and_operation_implementation_explicitly_permitted=False)),
        ("position positivity", lambda p: p["tsi_semantic_review"].update(position_positive_constraint_in_xsd=True)),
        ("supplemental runtime", lambda p: p["tsi_semantic_review"].update(supplemental_runtime_consumption=True)),
    ]
    for name, mutate in controls:
        trial = copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try:
            verify_tsi21(trial)
        except (ValueError, ValidationError):
            print("OK TSI V2.1 negative control rejected:", name)
        else:
            raise ValueError("TSI V2.1 negative control accepted: " + name)
    return len(controls)


def test_tsi21_xml():
    schema = etree.XMLSchema(etree.parse(str(ROOT / SX)))
    checks = []

    def xml(root, body):
        return f"<{root}>{body}</{root}>"

    def check(selected, root, body, expected, label):
        node = etree.fromstring(xml(root, body).encode())
        actual = selected.validate(node)
        require(actual == expected, label + ": unexpected XSD result " + str(selected.error_log.last_error))
        checks.append(expected)
        print("OK TSI V2.1 XML", label, "expected", "valid" if expected else "invalid")

    flat = ("<CoachNumber><Value>coach-1</Value></CoachNumber>"
            "<FrontCabin><Value>A</Value></FrontCabin><RearCabin><Value>B</Value></RearCabin>"
            "<CoachPositionInTrainSet><Value>1</Value></CoachPositionInTrainSet>"
            "<CoupledSide>A</CoupledSide><CoachState>Master</CoachState>")
    coupled = "<CoupledSide>A</CoupledSide>"
    for label, body, expected in [
        ("flat coach", flat, True),
        ("optional CoachType", "<CoachType><Value>EMU</Value></CoachType>" + flat, True),
        ("omitted CoupledSide", flat.replace(coupled, ""), True),
        ("explicit None", flat.replace(coupled, "<CoupledSide>None</CoupledSide>"), True),
        ("invalid CoupledSide", flat.replace(coupled, "<CoupledSide>invalid</CoupledSide>"), False),
        ("duplicate CoupledSide", flat.replace(coupled, coupled * 2), False),
        ("missing CoachState", flat.replace("<CoachState>Master</CoachState>", ""), False),
        ("two flat coaches", flat * 2, False),
        ("later wrapper", "<SingleCoach>" + flat + "</SingleCoach>", False),
        ("annotation position not XSD restriction", flat.replace("<Value>1</Value>", "<Value>0</Value>"), True),
        ("annotation cabin not XSD enum", flat.replace("<Value>A</Value>", "<Value>Cabin-X</Value>"), True),
        ("Get error-only not a branch", "<OperationErrorMessage><Value>error</Value></OperationErrorMessage>", False),
    ]:
        check(schema, R, body, expected, label)
    check(schema, S + ".GetTrainSetCompositionRequest", "", False, "absent Get request root")
    ip = "<Client-IP-Address><Value>192.0.2.2</Value></Client-IP-Address>"
    optional = "<ReplyPort><Value>8080</Value></ReplyPort><ReplyPath><Value>/callback</Value></ReplyPath>"
    active = "<Active><Value>true</Value></Active>"
    err = "<OperationErrorMessage><Value>error</Value><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>"
    # Test-only typed roots distinguish real Common declarations from absent
    # service/generic global roots; never imply an HTTP or XML receipt binding.
    with tempfile.TemporaryDirectory(prefix="tsi21_") as folder:
        folder = Path(folder)
        for filename in BLOBS:
            shutil.copyfile(ROOT / filename, folder / filename)
        test_xsd = folder / "test_types.xsd"
        roots = "".join(f'<xs:element name="Test{v}{k}" type="{v}{k}Structure"/>'
                        for v in ("Subscribe", "Unsubscribe") for k in ("Request", "Response"))
        test_xsd.write_text('<xs:schema xmlns:xs="' + NS["xs"] + '"><xs:include schemaLocation="'
                            + SX + '"/>' + roots + '</xs:schema>', encoding="utf-8")
        typed = etree.XMLSchema(etree.parse(str(test_xsd)))
        for v in ("Subscribe", "Unsubscribe"):
            for name, body in [(v + "Request", ip), (v + "Response", active),
                               (S + "." + v + "TrainSetCompositionRequest", ip),
                               (S + "." + v + "TrainSetCompositionResponse", active)]:
                check(schema, name, body, False, "absent wire root " + name)
            request = "Test" + v + "Request"
            response = "Test" + v + "Response"
            for label, body, expected in [
                ("required IP", ip, True), ("full callback fields", ip + optional, True),
                ("missing IP", optional, False), ("Reply-Path alias", ip + optional.replace("ReplyPath", "Reply-Path"), False),
                ("CoachNumber parameter", ip + "<CoachNumber><Value>1</Value></CoachNumber>", False),
            ]:
                check(typed, request, body, expected, v + " type-only request " + label)
            for label, body, expected in [
                ("Active", active, True), ("error", err, True), ("both choice branches", active + err, False),
                ("empty choice", "", False), ("Heartbeat", active + "<Heartbeat>PT10S</Heartbeat>", False),
                ("unsupported enum", err.replace("DataNotValid", "OperationNotSupported"), False),
                ("error wrapper missing Value", "<OperationErrorMessage><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>", False),
            ]:
                check(typed, response, body, expected, v + " type-only ACK " + label)
    check(schema, "DataAcceptedResponse", "", False, "receipt type is not global root")
    require(len(checks) == 46, "fixed XML fixture inventory")
    return sum(checks), len(checks) - sum(checks)


if __name__ == "__main__":
    data = load(TSI21)
    verify_tsi21(data)
    negatives = test_tsi21_negative_controls(data)
    valid, invalid = test_tsi21_xml()
    print(f"PASSED: TSI V2.1 3 reviewed unresolved operations; one global/local response, 1 GET/2 POST, one ordinary family; {negatives} rejected manifest controls; {valid} valid/{invalid} invalid XML controls; no probes")
