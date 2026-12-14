#!/usr/bin/env python3
"""EV-109: executable evidence for TrainSet V2.1 deep-read findings.

Confirms against the exact stored official V2.1 service schemas:
- TSI-001: GetTrainSetCompositionResponse models one flat coach record and
  cannot carry the PDF-described sequence of multiple coach records.
- TSM-001: V2.1 exposes TrainSetManagementService.GetTrainSetComposition
  as the global response payload root; the later ...Response name does not
  exist in V2.1.
- TSD-001: the V2.1 TrainSetDataService service schema exposes only Retrieve
  operations; the PDF-described Subscribe/Unsubscribe service operations are
  absent even though generic Common subscription structures exist.

No schema is changed by this harness.
"""
from __future__ import annotations

from pathlib import Path
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
XS = "http://www.w3.org/2001/XMLSchema"
NS = {"xs": XS}


def parse(name: str) -> etree._ElementTree:
    return etree.parse(str(ROOT / name))


def compile_schema(name: str) -> etree.XMLSchema:
    return etree.XMLSchema(parse(name))


def validate(schema: etree.XMLSchema, xml: str, expected: bool, label: str) -> bool:
    node = etree.fromstring(xml.encode("utf-8"))
    actual = bool(schema.validate(node))
    if actual == expected:
        print(f"OK  {label} (expected {'valid' if expected else 'invalid'})")
        if not actual and schema.error_log.last_error is not None:
            print(f"    evidence: {schema.error_log.last_error}")
        return True
    print(f"ERR {label}: expected {'valid' if expected else 'invalid'}, got {'valid' if actual else 'invalid'}")
    if schema.error_log.last_error is not None:
        print(f"    {schema.error_log.last_error}")
    return False


def coach_fields(number: str, position: int, state: str) -> str:
    return f'''<CoachNumber><Value>{number}</Value></CoachNumber>
  <FrontCabin><Value>A</Value></FrontCabin>
  <RearCabin><Value>B</Value></RearCabin>
  <CoachPositionInTrainSet><Value>{position}</Value></CoachPositionInTrainSet>
  <CoupledSide>A</CoupledSide>
  <CoachState>{state}</CoachState>'''


def run_tsi001() -> int:
    failures = 0
    filename = "IBIS-IP_TrainSetInformationService_V2.1.xsd"
    tree = parse(filename)
    schema = etree.XMLSchema(tree)
    print("\nTSI-001 - TrainSetInformationService V2.1")
    print(f"OK  compiled {filename}")

    seq = tree.xpath(
        "/xs:schema/xs:complexType[@name='TrainSetInformationService.GetTrainSetCompositionResponseStructure']/xs:sequence",
        namespaces=NS,
    )
    if not seq:
        print("ERR response structure sequence not found")
        failures += 1
    else:
        elems = seq[0].xpath("./xs:element", namespaces=NS)
        names = [e.get("name") for e in elems]
        repeated = [e.get("name") for e in elems if e.get("maxOccurs", "1") not in ("1", None)]
        expected_names = [
            "CoachType", "CoachNumber", "FrontCabin", "RearCabin",
            "CoachPositionInTrainSet", "CoupledSide", "CoachState",
        ]
        ok_names = names == expected_names
        ok_flat = not repeated and all(e.get("maxOccurs", "1") == "1" for e in elems)
        print(("OK  " if ok_names else "ERR ") + f"flat coach-field order = {names}")
        print(("OK  " if ok_flat else "ERR ") + "no repeated coach wrapper / no repeated coach field in response structure")
        failures += 0 if ok_names else 1
        failures += 0 if ok_flat else 1

    one = f'''<TrainSetInformationService.GetTrainSetCompositionResponse>
  {coach_fields("coach-1", 1, "Master")}
</TrainSetInformationService.GetTrainSetCompositionResponse>'''
    if not validate(schema, one, True, "one flat coach record validates"):
        failures += 1

    two = f'''<TrainSetInformationService.GetTrainSetCompositionResponse>
  {coach_fields("coach-1", 1, "Master")}
  {coach_fields("coach-2", 2, "Slave")}
</TrainSetInformationService.GetTrainSetCompositionResponse>'''
    if not validate(schema, two, False, "second PDF-described coach record is rejected"):
        failures += 1

    if failures == 0:
        print("PASSED: TSI-001 V2.1 multi-coach modelling limitation executable-confirmed")
    return failures


def run_tsm001() -> int:
    failures = 0
    filename = "IBIS-IP_TrainSetManagementService_V2.1.xsd"
    tree = parse(filename)
    schema = etree.XMLSchema(tree)
    print("\nTSM-001 - TrainSetManagementService V2.1")
    print(f"OK  compiled {filename}")

    globals_ = {
        n.get("name"): n.get("type")
        for n in tree.xpath("/xs:schema/xs:element", namespaces=NS)
    }
    group = {
        n.get("name"): n.get("type")
        for n in tree.xpath(
            "/xs:schema/xs:group[@name='TrainSetManagementServiceOperations']//xs:element",
            namespaces=NS,
        )
    }
    old = "TrainSetManagementService.GetTrainSetComposition"
    corrected = "TrainSetManagementService.GetTrainSetCompositionResponse"
    expected_type = "TrainSetInformationService.GetTrainSetCompositionResponseStructure"

    checks = [
        (globals_.get(old) == expected_type, f"global V2.1 root {old} -> {globals_.get(old)!r}"),
        (corrected not in globals_, f"later corrected root {corrected} absent globally in V2.1"),
        (group.get(old) == expected_type, f"V2.1 operation group uses {old}"),
        (corrected not in group, f"later corrected root absent from V2.1 operation group"),
    ]
    for ok, label in checks:
        print(("OK  " if ok else "ERR ") + label)
        failures += 0 if ok else 1

    old_xml = f'''<{old}>
  {coach_fields("coach-1", 1, "Master")}
</{old}>'''
    if not validate(schema, old_xml, True, "V2.1 old-name composition payload root validates"):
        failures += 1

    corrected_xml = f'''<{corrected}>
  {coach_fields("coach-1", 1, "Master")}
</{corrected}>'''
    if not validate(schema, corrected_xml, False, "later corrected ...Response root is not a V2.1 global root"):
        failures += 1

    if failures == 0:
        print("PASSED: TSM-001 V2.1 response-root naming discrepancy executable-confirmed")
    return failures


def run_tsd001() -> int:
    failures = 0
    filename = "IBIS-IP_TrainSetDataService_V2.1.xsd"
    tree = parse(filename)
    etree.XMLSchema(tree)
    print("\nTSD-001 - TrainSetDataService V2.1")
    print(f"OK  compiled {filename}")

    group_names = {
        n.get("name")
        for n in tree.xpath(
            "/xs:schema/xs:group[@name='TrainSetDataServiceOperations']//xs:element",
            namespaces=NS,
        )
    }
    global_names = {
        n.get("name")
        for n in tree.xpath("/xs:schema/xs:element", namespaces=NS)
    }
    expected_retrieve = {
        "TrainSetDataService.RetrieveTripRefRequest",
        "TrainSetDataService.RetrieveTripRefResponse",
        "TrainSetDataService.RetrieveTripInformationRequest",
        "TrainSetDataService.RetrieveTripInformationResponse",
    }
    missing_service_subscription = {
        "TrainSetDataService.SubscribeTripRefRequest",
        "TrainSetDataService.SubscribeTripRefResponse",
        "TrainSetDataService.UnsubscribeTripRefRequest",
        "TrainSetDataService.UnsubscribeTripRefResponse",
        "TrainSetDataService.SubscribeTripInformationRequest",
        "TrainSetDataService.SubscribeTripInformationResponse",
        "TrainSetDataService.UnsubscribeTripInformationRequest",
        "TrainSetDataService.UnsubscribeTripInformationResponse",
    }

    ok_retrieve_group = expected_retrieve <= group_names
    ok_retrieve_global = expected_retrieve <= global_names
    ok_sub_group_absent = not (missing_service_subscription & group_names)
    ok_sub_global_absent = not (missing_service_subscription & global_names)
    for ok, label in [
        (ok_retrieve_group, "all four Retrieve request/response members exist in V2.1 operation group"),
        (ok_retrieve_global, "all four Retrieve request/response roots exist globally"),
        (ok_sub_group_absent, "PDF-described service-specific Subscribe/Unsubscribe members are absent from V2.1 operation group"),
        (ok_sub_global_absent, "PDF-described service-specific Subscribe/Unsubscribe roots are absent globally in V2.1 service XSD"),
    ]:
        print(("OK  " if ok else "ERR ") + label)
        failures += 0 if ok else 1

    # Control: absence is service-specific, not absence of generic subscription infrastructure.
    common = parse("IBIS-IP_common_V2.0.xsd")
    common_types = {
        n.get("name")
        for n in common.xpath("/xs:schema/xs:complexType", namespaces=NS)
    }
    generic_expected = {
        "SubscribeRequestStructure", "SubscribeResponseStructure",
        "UnsubscribeRequestStructure", "UnsubscribeResponseStructure",
    }
    ok_generic = generic_expected <= common_types
    print(("OK  " if ok_generic else "ERR ") + "generic Common V2.0 subscription request/response structures exist")
    failures += 0 if ok_generic else 1

    if failures == 0:
        print("PASSED: TSD-001 V2.1 service-specific subscription operation gap executable-confirmed")
        print("NOTE: generic Common subscription infrastructure exists; gap is in TrainSetDataService operation/root modelling")
    return failures



def run_tsd001_boundary() -> int:
    """Current regression extension: parameterised subscriptions, not sparse groups alone.

    Preserve historical EV-109 assertions above. No production schema, root
    alias, HTTP behaviour or resolver changes. Test-only roots expose shared
    Common types where the exact historical schema has no global declaration.
    """
    import hashlib
    import tempfile

    print("\nTSD-001 - V2.1/V2.2 exact subscription correction boundary")
    failures = 0

    def check(ok, label):
        nonlocal failures
        print(("OK  " if ok else "ERR ") + "TSD001-boundary: " + label)
        failures += not ok

    pins = {
        "V2.1": {
            "IBIS-IP_TrainSetDataService_V2.1.xsd": "c2cdb73fcae265a2e4e0349ac6072e3548e36d8b",
            "IBIS-IP_common_V2.0.xsd": "8608e3dcd665c197c34da7f6ec6af5a3758da164",
            "IBIS-IP_Enumerations_V2.0.xsd": "27e3c183b00381d959622d13c10543123af8eef6",
            "IBIS-IP_CustomerInformationService_V2.0.xsd": "fa8f0a51ad5f612660c9532c8557ad1ca473a908",
        },
        "V2.2": {
            "IBIS-IP_TrainSetDataService_V2.2.xsd": "7a132894c281d613e16514a6fa1bcbffe713d066",
            "IBIS-IP_common_V2.2.xsd": "468fee6d177e7185dbcd5d3f90cfb114e29e01ae",
            "IBIS-IP_Enumerations_V2.2.xsd": "2a23b512379b18e8f122ac1272cef8229fb86283",
        },
    }
    prefix = "TrainSetDataService."
    coach = "<CoachNumber><Value>coach-2</Value></CoachNumber>"
    ip = "<Client-IP-Address><Value>192.0.2.2</Value></Client-IP-Address>"
    optional = "<ReplyPort><Value>8080</Value></ReplyPort><ReplyPath><Value>/callback</Value></ReplyPath>"

    def xml(root, inner):
        return f"<{root}>{inner}</{root}>"

    for version, files in pins.items():
        name = next(iter(files))
        for filename, expected in files.items():
            raw = (ROOT / filename).read_bytes()
            digest = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
            check(digest == expected, f"{version} exact Git blob {filename}")
        tree = parse(name)
        schema = compile_schema(name)
        global_names = set(tree.xpath("/xs:schema/xs:element/@name", namespaces=NS))
        group = dict((e.get("name"), e.get("type")) for e in tree.xpath(
            "/xs:schema/xs:group[@name='TrainSetDataServiceOperations']/xs:sequence/xs:element",
            namespaces=NS))
        retrieve = {prefix + "Retrieve" + data + suffix
                    for data in ("TripRef", "TripInformation") for suffix in ("Request", "Response")}
        requests = {prefix + action + data + "Request"
                    for action in ("Subscribe", "Unsubscribe") for data in ("TripRef", "TripInformation")}
        event_roots = {prefix + "Subscribe" + data + "Response" for data in ("TripRef", "TripInformation")}
        unsub_acks = {prefix + "Unsubscribe" + data + "Response" for data in ("TripRef", "TripInformation")}
        check(global_names == (retrieve if version == "V2.1" else retrieve | requests | event_roots),
              f"{version} exact service-global root set")
        check(set(group) == (retrieve if version == "V2.1" else retrieve | requests | event_roots | unsub_acks),
              f"{version} exact local operation group set")

        for data in ("TripRef", "TripInformation"):
            root = prefix + "Retrieve" + data + "Request"
            failures += not validate(schema, xml(root, coach), True, f"TSD001-boundary: {version} {root} CoachNumber only")
            failures += not validate(schema, xml(root, ip + coach), False, f"TSD001-boundary: {version} Retrieve rejects callback fields")

        for root in sorted(requests):
            if version == "V2.1":
                failures += not validate(schema, xml(root, coach), False, f"TSD001-boundary: V2.1 {root} absent")
                failures += not validate(schema, xml(root, ip + coach), False, f"TSD001-boundary: V2.1 {root} cannot borrow V2.2 shape")
            else:
                type_name = prefix + ("TrainSetUnsubscribeRequestStructure" if ".Unsubscribe" in root
                                      else "TrainSetSubscribeRequestStructure")
                check(group[root] == type_name, f"{root} exact local request type")
                failures += not validate(schema, xml(root, ip + coach), True, f"TSD001-boundary: V2.2 {root} required fields")
                failures += not validate(schema, xml(root, ip + optional + coach), True, f"TSD001-boundary: V2.2 {root} full fields")
                failures += not validate(schema, xml(root, ip), False, f"TSD001-boundary: V2.2 {root} missing CoachNumber")
                failures += not validate(schema, xml(root, coach), False, f"TSD001-boundary: V2.2 {root} missing Client-IP-Address")

        if version == "V2.1":
            # The Common V2.0 types exist; do not infer a production root.
            # A test-only wrapper isolates type behaviour, not service endpoints.
            with tempfile.TemporaryDirectory(prefix="tsd001_") as folder:
                folder = Path(folder)
                for filename in files:
                    (folder / filename).write_bytes((ROOT / filename).read_bytes())
                harness = folder / "test.xsd"
                harness.write_text(
                    f'<xs:schema xmlns:xs="{XS}"><xs:include schemaLocation="{name}"/>'
                    '<xs:element name="TestSubscribe" type="SubscribeRequestStructure"/>'
                    '<xs:element name="TestUnsubscribe" type="UnsubscribeRequestStructure"/>'
                    '</xs:schema>', encoding="utf-8")
                typed = etree.XMLSchema(etree.parse(str(harness)))
                for root in ("TestSubscribe", "TestUnsubscribe"):
                    failures += not validate(typed, xml(root, ip + optional), True, f"TSD001-boundary: V2.1 {root} generic callback data")
                    failures += not validate(typed, xml(root, ip + optional + coach), False, f"TSD001-boundary: V2.1 {root} cannot carry CoachNumber")
        else:
            for root in sorted(event_roots):
                check(group[root] == "SubscribeResponseStructure", f"V2.2 {root} local acknowledgement; global event kept distinct")
            for root in sorted(unsub_acks):
                check(group[root] == "UnsubscribeResponseStructure" and root not in global_names,
                      f"V2.2 {root} local generic acknowledgement; no service-global alias")

    if failures == 0:
        print("PASSED: TSD-001 exact V2.1/V2.2 parameterised subscription boundary")
    return failures


def run_tsi001_boundary() -> int:
    """Prove the corrected official release, without back-applying it."""
    import hashlib

    failures = 0
    print("\nTSI-001 - exact V2.1/V2.2 composition cardinality boundary")
    pins = {
    "2.1": [
        [
            "IBIS-IP_TrainSetInformationService_V2.1.xsd",
            "897f373e31b76aa23d8bc206854b042524e4c102"
        ],
        [
            "IBIS-IP_common_V2.0.xsd",
            "8608e3dcd665c197c34da7f6ec6af5a3758da164"
        ],
        [
            "IBIS-IP_Enumerations_V2.0.xsd",
            "27e3c183b00381d959622d13c10543123af8eef6"
        ]
    ],
    "2.2": [
        [
            "IBIS-IP_TrainSetInformationService_V2.2.xsd",
            "7ab1f8f892bfcea2a8b8a055f07de92c143356f9"
        ],
        [
            "IBIS-IP_common_V2.2.xsd",
            "468fee6d177e7185dbcd5d3f90cfb114e29e01ae"
        ],
        [
            "IBIS-IP_Enumerations_V2.2.xsd",
            "2a23b512379b18e8f122ac1272cef8229fb86283"
        ]
    ]
}
    schemas = {}
    for version, files in pins.items():
        for filename, expected in files:
            raw = (ROOT / filename).read_bytes()
            actual = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
            ok = actual == expected
            print(("OK  " if ok else "ERR ") + f"TSI001-boundary {version} exact Git blob {filename}")
            failures += not ok
        schemas[version] = compile_schema(files[0][0])

    root = "TrainSetInformationService.GetTrainSetCompositionResponse"
    def payload(content):
        return f"<{root}>{content}</{root}>"
    first = coach_fields("coach-1", 1, "Master")
    second = coach_fields("coach-2", 2, "Slave")
    wrapped1 = f"<SingleCoach>{first}</SingleCoach>"
    wrapped2 = f"<SingleCoach>{second}</SingleCoach>"
    cases = [
        ("2.1", first, True, "first flat coach valid"),
        ("2.1", second, True, "second flat coach independently valid"),
        ("2.1", first + second, False, "two flat coaches rejected"),
        ("2.1", wrapped1, False, "later SingleCoach wrapper rejected"),
        ("2.1", wrapped1 + wrapped2, False, "later multi-coach wrappers rejected"),
        ("2.2", wrapped1, True, "corrected one SingleCoach valid"),
        ("2.2", wrapped1 + wrapped2, True, "corrected two SingleCoach valid"),
        ("2.2", "", False, "zero SingleCoach rejected"),
        ("2.2", first, False, "historical flat shape rejected"),
        ("2.2", first + second, False, "two historical flat records rejected"),
        ("2.2", wrapped1 + "<SingleCoach/>", False, "malformed second SingleCoach rejected"),
    ]
    for version, content, expected, label in cases:
        failures += not validate(schemas[version], payload(content), expected,
                                 f"TSI001-boundary V{version}: {label}")
    schema21 = schemas["2.1"]
    schema21.validate(etree.fromstring(payload(first + second).encode()))
    err = schema21.error_log.last_error
    ok = err is not None and err.type_name == "SCHEMAV_ELEMENT_CONTENT" and "CoachNumber" in err.message and "not expected" in err.message
    print(("OK  " if ok else "ERR ") + "TSI001-boundary decisive second CoachNumber extra-content rejection")
    failures += not ok
    if not failures:
        print("PASSED: TSI-001 exact V2.1/V2.2 cardinality correction boundary")
    return failures


def run_tsm001_boundary() -> int:
    """Prove exact global root correction, not the stale local group."""
    import hashlib

    failures = 0
    pins = {
    "2.1": [
        [
            "IBIS-IP_TrainSetManagementService_V2.1.xsd",
            "add9d1cb37e5759ff7a77855b239108d38373206"
        ],
        [
            "IBIS-IP_TrainSetInformationService_V2.1.xsd",
            "897f373e31b76aa23d8bc206854b042524e4c102"
        ],
        [
            "IBIS-IP_common_V2.0.xsd",
            "8608e3dcd665c197c34da7f6ec6af5a3758da164"
        ],
        [
            "IBIS-IP_Enumerations_V2.0.xsd",
            "27e3c183b00381d959622d13c10543123af8eef6"
        ]
    ],
    "2.2": [
        [
            "IBIS-IP_TrainSetManagementService_V2.2.xsd",
            "da9465d6683e3f7d54a546ab4a13739fb3c3e902"
        ],
        [
            "IBIS-IP_TrainSetInformationService_V2.2.xsd",
            "7ab1f8f892bfcea2a8b8a055f07de92c143356f9"
        ],
        [
            "IBIS-IP_common_V2.2.xsd",
            "468fee6d177e7185dbcd5d3f90cfb114e29e01ae"
        ],
        [
            "IBIS-IP_Enumerations_V2.2.xsd",
            "2a23b512379b18e8f122ac1272cef8229fb86283"
        ]
    ]
}
    old = "TrainSetManagementService.GetTrainSetComposition"
    corrected = old + "Response"
    response_type = "TrainSetInformationService.GetTrainSetCompositionResponseStructure"
    schemas = {}
    def check(ok, label):
        nonlocal failures
        print(("OK  " if ok else "ERR ") + "TSM001-boundary: " + label)
        failures += not ok
    for version, files in pins.items():
        for filename, expected in files:
            raw = (ROOT / filename).read_bytes()
            actual = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
            check(actual == expected, f"V{version} exact Git blob {filename}")
        name = files[0][0]
        tree = parse(name)
        schemas[version] = compile_schema(name)
        globals_ = {e.get("name"): e.get("type") for e in tree.xpath("/xs:schema/xs:element", namespaces=NS)}
        group = {e.get("name"): e.get("type") for e in tree.xpath("/xs:schema/xs:group[@name='TrainSetManagementServiceOperations']/xs:sequence/xs:element", namespaces=NS)}
        check(globals_.get(old if version == "2.1" else corrected) == response_type,
              f"V{version} exact global response type/name")
        check((corrected if version == "2.1" else old) not in globals_,
              f"V{version} other root absent globally")
        check(group.get(old) == response_type and corrected not in group,
              f"V{version} old local member remains (V2.2 separate TSM-002)")
    first = coach_fields("coach-1", 1, "Master")
    second = coach_fields("coach-2", 2, "Slave")
    wrapped = f"<SingleCoach>{first}</SingleCoach>"
    two = wrapped + f"<SingleCoach>{second}</SingleCoach>"
    def xml(root, content):
        return f"<{root}>{content}</{root}>"
    cases = [
        ("2.1", old, first, True, "historical global root + flat content"),
        ("2.1", corrected, first, False, "corrected name absent globally"),
        ("2.1", old, wrapped, False, "later wrapper rejected under historical root"),
        ("2.1", old, "", False, "malformed historical content rejected"),
        ("2.2", corrected, wrapped, True, "corrected root + one wrapped coach"),
        ("2.2", corrected, two, True, "corrected root + two wrapped coaches"),
        ("2.2", old, wrapped, False, "stale local name absent globally"),
        ("2.2", corrected, first, False, "flat diagram shape rejected (separate TSM-003)"),
        ("2.2", corrected, "", False, "missing required wrapper rejected"),
    ]
    for version, root, content, expected, label in cases:
        failures += not validate(schemas[version], xml(root, content), expected,
                                 f"TSM001-boundary V{version}: {label}")
    for version, root, content in [("2.1", corrected, first), ("2.2", old, wrapped)]:
        schema = schemas[version]
        schema.validate(etree.fromstring(xml(root, content).encode()))
        err = schema.error_log.last_error
        check(err is not None and err.type_name == "SCHEMAV_CVC_ELT_1" and root in err.message,
              f"V{version} decisive missing global declaration")
    if not failures:
        print("PASSED: TSM-001 exact V2.1/V2.2 global response-name correction boundary")
    return failures



def run_tsm003_structure() -> int:
    """Target stale diagram shape, with negative controls for diagnostic isolation."""
    failures = 0
    historical = compile_schema("IBIS-IP_TrainSetManagementService_V2.1.xsd")
    current = compile_schema("IBIS-IP_TrainSetManagementService_V2.2.xsd")
    old = "TrainSetManagementService.GetTrainSetComposition"
    root = old + "Response"
    tsi = "TrainSetInformationService.GetTrainSetCompositionResponse"
    first = coach_fields("coach-1", 1, "Master")
    second = coach_fields("coach-2", 2, "Slave")
    # Optional CoachType first, with same valid historical record.
    typed = "<CoachType><Value>EMU</Value></CoachType>" + first
    def xml(name, body):
        return f"<{name}>{body}</{name}>"
    def wrap(body):
        return f"<SingleCoach>{body}</SingleCoach>"
    def check(ok, label):
        nonlocal failures
        print(("OK  " if ok else "ERR ") + "TSM003-structure: " + label)
        failures += not ok
    def flat_fixture_matches(name, body):
        # Test-only discriminator model, not an implemented SDK matcher.
        node = etree.fromstring(xml(name, body).encode())
        invalid = not current.validate(node)
        error = current.error_log.last_error
        return (name == root and invalid and error is not None
                and error.type_name == "SCHEMAV_ELEMENT_CONTENT"
                and "SingleCoach" in error.message
                and any(f"Element '{field}'" in error.message for field in ("CoachType", "CoachNumber"))
                and historical.validate(etree.fromstring(xml(old, body).encode())))
    for label, body in (("flat record without CoachType", first), ("optional CoachType flat record", typed)):
        check(historical.validate(etree.fromstring(xml(old, body).encode())), label + " valid historical body")
        check(flat_fixture_matches(root, body), label + " decisive V2.2 direct-field rejection")
        check(current.validate(etree.fromstring(xml(root, wrap(body)).encode())), label + " valid with normative wrapper")
    cases = [
        (root, wrap(first) + wrap(second), True, "multiple wrapped coaches"),
        (root, "", False, "empty body"),
        (root, "<CoachNumber><Value>coach-1</Value></CoachNumber>", False, "incomplete flat record"),
        (root, first + second, False, "two historical flat records"),
        (root, "<SingleCoach/>", False, "malformed wrapper"),
        (root, wrap(first) + "<SingleCoach/>", False, "malformed second wrapper"),
        (root, first.replace("<CoachState>Master</CoachState>", "<CoachState>INVALID</CoachState>"), False, "invalid flat enumeration"),
        (old, first, False, "old global name (TSM-002 context, not diagram advisory)"),
        (tsi, first, False, "different TSI root"),
        (root, "<Unknown/>", False, "unrelated field"),
    ]
    for name, body, valid, label in cases:
        check(current.validate(etree.fromstring(xml(name, body).encode())) == valid, label + " normative result")
        check(not flat_fixture_matches(name, body), label + " excluded from narrow diagram discriminator")
    if not failures:
        print("PASSED: TSM-003 stale diagram structure and targeted negative controls")
    return failures



def run_coupled_side_optionality_candidate() -> int:
    """Isolate CoupledSide from root-name and repeated-record discrepancies.

    The old PDF diagram depicts a mandatory CoupledSide in the shared TSI
    structure. All four exact official profiles should accept its omission.
    This is synthetic XML evidence only, not a provider probe or SDK matcher.
    The preceding TSI/TSM boundary checks pin the complete closures by blob.
    """
    failures = 0
    prefix = "CoupledSide-optionality-candidate"
    print(f"\n{prefix} - exact TSI/TSM V2.1 and V2.2")
    old_management_root = "TrainSetManagementService.GetTrainSetComposition"
    profiles = [
        ("TSI V2.1", "IBIS-IP_TrainSetInformationService_V2.1.xsd",
         "TrainSetInformationService.GetTrainSetCompositionResponse", False),
        ("TSM V2.1", "IBIS-IP_TrainSetManagementService_V2.1.xsd",
         old_management_root, False),
        ("TSI V2.2", "IBIS-IP_TrainSetInformationService_V2.2.xsd",
         "TrainSetInformationService.GetTrainSetCompositionResponse", True),
        ("TSM V2.2", "IBIS-IP_TrainSetManagementService_V2.2.xsd",
         old_management_root + "Response", True),
    ]

    full = coach_fields("coach-1", 1, "Master")
    literal = "<CoupledSide>A</CoupledSide>"
    assert full.count(literal) == 1
    # Change just the optional field; the other controls distinguish actual
    # enum/cardinality failures from an incorrectly inferred presence duty.
    cases = [
        ("omitted optional field", full.replace(literal, ""), True),
        *[(f"valid value {value}", full.replace(
            literal, f"<CoupledSide>{value}</CoupledSide>"), True)
          for value in ("None", "A", "B", "A+B")],
        ("empty enumeration", full.replace(literal, "<CoupledSide/>"), False),
        ("invalid enumeration", full.replace(
            literal, "<CoupledSide>INVALID</CoupledSide>"), False),
        ("duplicate optional field", full.replace(literal, literal * 2), False),
        ("missing required CoachState", full.replace(
            "<CoachState>Master</CoachState>", ""), False),
    ]

    for label, filename, root, wrapped in profiles:
        schema = compile_schema(filename)
        for case, body, expected in cases:
            if wrapped:
                body = f"<SingleCoach>{body}</SingleCoach>"
            xml = f"<{root}>{body}</{root}>"
            failures += not validate(schema, xml, expected,
                                     f"{prefix}: {label}: {case}")

    if not failures:
        print("PASSED: CoupledSide optionality candidate: 20 valid / 16 invalid XML controls")
    return failures


def main() -> int:
    failures = run_tsi001() + run_tsi001_boundary() + run_tsm001() + run_tsm001_boundary() + run_tsm003_structure() + run_tsd001() + run_tsd001_boundary()
    failures += run_coupled_side_optionality_candidate()
    if failures:
        print(f"\nFAILED: {failures} EV-109 check(s) did not match expectation")
        return 1
    print("\nPASSED: EV-109 TrainSet V2.1 deep-read evidence completed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
