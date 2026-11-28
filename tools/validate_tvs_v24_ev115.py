#!/usr/bin/env python3
"""EV-115: candidate/integration TicketValidationService V2.4 evidence.

IMPORTANT AUTHORITY BOUNDARY
----------------------------
The tested V2.4 schema family is candidate/integration material in
`dev/schema-integration`. No VDV-301-2.4 release tag exists, and current
upstream master is dependency-incomplete for the referenced Common V2.4 file.
Therefore a PASS here is NOT official-release V2.4 XSD conformance.

No source XSD is modified.
"""

from __future__ import annotations

import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory

from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
SERVICE = ROOT / "IBIS-IP_TicketValidationService_V2.4.xsd"
COMMON = ROOT / "IBIS-IP_common_V2.4.xsd"
ENUMS = ROOT / "IBIS-IP_Enumerations_V2.4.xsd"
XS = "http://www.w3.org/2001/XMLSchema"
NS = {"xs": XS}

EXPECTED_GIT_BLOBS = {
    SERVICE.name: "34b18b8c874e325dd923b366a72bb0ebee32e59e",
    COMMON.name: "1946fd37e29ced605654f49ea3d98cd2fbbdc8e4",
    ENUMS.name: "2afed8cf23afa91db92b0f043cc5b4ad428b0f25",
}


def git_blob_sha(data: bytes) -> str:
    header = f"blob {len(data)}\0".encode("ascii")
    return hashlib.sha1(header + data).hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)
    print(f"OK  {message}")


def schema_names(tree: etree._ElementTree, kind: str) -> set[str]:
    return {
        n
        for n in tree.xpath(f"//xs:{kind}/@name", namespaces=NS)
        if isinstance(n, str)
    }


def compile_probe(body: str) -> etree.XMLSchema:
    with TemporaryDirectory(prefix="ev115_") as td:
        td_path = Path(td)
        for src in (SERVICE, COMMON, ENUMS):
            (td_path / src.name).write_bytes(src.read_bytes())
        probe = td_path / "ev115_probe.xsd"
        probe.write_text(
            "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
            f"<xs:schema xmlns:xs=\"{XS}\" elementFormDefault=\"qualified\">\n"
            f"  <xs:include schemaLocation=\"{SERVICE.name}\"/>\n"
            f"{body}\n"
            "</xs:schema>\n",
            encoding="utf-8",
        )
        return etree.XMLSchema(etree.parse(str(probe)))


def expect_probe_compile_failure(body: str, expected_fragment: str) -> None:
    try:
        compile_probe(body)
    except etree.XMLSchemaParseError as exc:
        text = str(exc.error_log)
        require(expected_fragment in text, f"negative probe fails because unavailable type contains {expected_fragment!r}")
        return
    raise AssertionError("negative probe unexpectedly compiled")


def validate_text(schema: etree.XMLSchema, root: str, text: str, expected: bool) -> None:
    doc = etree.fromstring(f"<{root}>{text}</{root}>".encode("utf-8"))
    actual = schema.validate(doc)
    require(actual is expected, f"{root} value {text!r} -> {'valid' if expected else 'invalid'}")
    if not expected:
        print(f"    evidence: {schema.error_log.last_error}")


def validate_xml(schema: etree.XMLSchema, xml: str, expected: bool, label: str) -> None:
    doc = etree.fromstring(xml.encode("utf-8"))
    actual = schema.validate(doc)
    require(actual is expected, f"{label} -> {'valid' if expected else 'invalid'}")
    if not expected:
        print(f"    evidence: {schema.error_log.last_error}")


def main() -> int:
    print("AUTHORITY: candidate/integration V2.4 family; NOT official-release V2.4 conformance")

    for path in (SERVICE, COMMON, ENUMS):
        data = path.read_bytes()
        actual = git_blob_sha(data)
        require(actual == EXPECTED_GIT_BLOBS[path.name], f"exact candidate/integration blob {path.name} = {actual}")

    service_tree = etree.parse(str(SERVICE))
    common_tree = etree.parse(str(COMMON))
    enum_tree = etree.parse(str(ENUMS))

    service_includes = service_tree.xpath("/xs:schema/xs:include/@schemaLocation", namespaces=NS)
    require(
        service_includes == [COMMON.name, ENUMS.name],
        "candidate TVS V2.4 include route is Common V2.4 + Enumerations V2.4",
    )
    common_includes = common_tree.xpath("/xs:schema/xs:include/@schemaLocation", namespaces=NS)
    require(ENUMS.name in common_includes, "candidate Common V2.4 includes Enumerations V2.4")

    exact_schema = etree.XMLSchema(service_tree)
    print(f"OK  compiled candidate/integration {SERVICE.name}")

    global_elements = set(service_tree.xpath("/xs:schema/xs:element/@name", namespaces=NS))
    service_complex_types = schema_names(service_tree, "complexType")

    # TVS-001: the new ShortHaul response is globally declared and structured,
    # but it is absent from the service operation inventory group.
    short_root = "TicketValidationService.GetCurrentShortHaulStopsResponse"
    require(short_root in global_elements, "TVS-001: ShortHaul response exists as a global element")
    require(
        "TicketValidationService.GetCurrentShortHaulStopsResponseStructure" in service_complex_types,
        "TVS-001: ShortHaul response structure exists",
    )
    require(
        "TicketValidationService.CurrentShortHaulStopsDataStructure" in service_complex_types,
        "TVS-001: ShortHaul data structure exists",
    )
    group_names = service_tree.xpath(
        "//xs:group[@name='TicketValidationServiceOperations']/xs:sequence/xs:element/@name",
        namespaces=NS,
    )
    require(short_root not in group_names, "TVS-001: ShortHaul response is omitted from TicketValidationServiceOperations")
    require(
        "TicketValidationService.GetCurrentTariffStopResponse" in group_names,
        "control: CurrentTariffStop response remains present in TicketValidationServiceOperations",
    )

    short_error = (
        "<TicketValidationService.GetCurrentShortHaulStopsResponse>"
        "<OperationErrorMessage><Value>test</Value></OperationErrorMessage>"
        "</TicketValidationService.GetCurrentShortHaulStopsResponse>"
    )
    validate_xml(exact_schema, short_error, True, "candidate ShortHaul global response error branch")

    # TVS001-inventory: synthetic group probe, not a wire envelope or runtime matcher.
    require(global_elements - set(group_names) == {short_root},
            "TVS001-inventory exact global/group difference is ShortHaul alone")
    require(len(group_names) == 6 and len(global_elements) == 7,
            "TVS001-inventory six group members and seven global elements")
    short_data = (
        f"<{short_root}><CurrentShortHaulStopsData>"
        "<TimeStamp><Value>2026-11-28T12:00:00Z</Value></TimeStamp>"
        f"</CurrentShortHaulStopsData></{short_root}>"
    )
    validate_xml(exact_schema, short_data, True, "TVS001-inventory standalone data branch")
    validate_xml(exact_schema, f"<{short_root}/>", False, "TVS001-inventory empty standalone response")
    group_probe = compile_probe(
        '<xs:element name="EV115.GroupProbe"><xs:complexType>'
        '<xs:group ref="TicketValidationServiceOperations"/>'
        '</xs:complexType></xs:element>'
    )
    group_parts = [
        f"<{name}><TripRef><Value>trip1</Value></TripRef></{name}>"
        if name.endswith("Request") else
        f"<{name}><OperationErrorMessage><Value>test</Value></OperationErrorMessage></{name}>"
        for name in group_names
    ]
    baseline = "".join(group_parts)
    validate_xml(group_probe, "<EV115.GroupProbe>" + baseline + "</EV115.GroupProbe>",
                 True, "TVS001-inventory complete six-member synthetic group")
    for position in range(len(group_parts) + 1):
        inserted = "".join(group_parts[:position]) + short_error + "".join(group_parts[position:])
        validate_xml(group_probe, "<EV115.GroupProbe>" + inserted + "</EV115.GroupProbe>",
                     False, f"TVS001-inventory extra ShortHaul at group position {position}")
        require(short_root in str(group_probe.error_log),
                f"TVS001-inventory rejection identifies ShortHaul at position {position}")
    preceding = [
        ("IBIS-IP_TicketValidationService_V2.1.xsd", "f6497e6469b82ee19b185c4de749d13a7ca60bed"),
        ("IBIS-IP_TicketValidationService_V2.2.xsd", "5a4be2b2ba66860f035777ec0458dba0790880e1"),
        ("IBIS-IP_TicketValidationService_V2.3.xsd", "b17591c5b067254dd3e2260f3ef2acd2e18394a9"),
    ]
    for filename, blob in preceding:
        previous = ROOT / filename
        require(git_blob_sha(previous.read_bytes()) == blob, f"TVS001-inventory exact predecessor {filename}")
        previous_tree = etree.parse(str(previous))
        require(not previous_tree.xpath("/xs:schema/xs:element[@name=$name]", namespaces=NS, name=short_root),
                f"TVS001-inventory no predecessor global declaration {filename}")
        previous_schema = etree.XMLSchema(previous_tree)
        validate_xml(previous_schema, short_error, False, f"TVS001-inventory predecessor rejects new root {filename}")


    # ShortHaul field declarations: independently confirm the new V2.4 body.
    current_stops_min = service_tree.xpath(
        "string(//xs:complexType[@name='TicketValidationService.CurrentShortHaulStopsDataStructure']"
        "/xs:sequence/xs:element[@name='CurrentTariffStop']/@minOccurs)", namespaces=NS
    )
    current_stops_max = service_tree.xpath(
        "string(//xs:complexType[@name='TicketValidationService.CurrentShortHaulStopsDataStructure']"
        "/xs:sequence/xs:element[@name='CurrentTariffStop']/@maxOccurs)", namespaces=NS
    )
    require(current_stops_min == "0" and current_stops_max == "unbounded", "ShortHaul CurrentTariffStop is 0:* in candidate XSD")

    short_trip_type = service_tree.xpath(
        "string(//xs:complexType[@name='TicketValidationService.CurrentShortHaulStopsDataStructure']"
        "/xs:sequence/xs:element[@name='CurrentTripRef']/@type)", namespaces=NS
    )
    require(short_trip_type == "IBIS-IP.NMTOKEN", "ShortHaul CurrentTripRef exact type is IBIS-IP.NMTOKEN")

    # TVS-002: RouteDeviation PDF type vs candidate XSD type/value set.
    route_dev_type = service_tree.xpath(
        "string(//xs:complexType[@name='TicketValidationService.VehicleDataStructure']"
        "/xs:sequence/xs:element[@name='RouteDeviation']/@type)", namespaces=NS
    )
    require(route_dev_type == "RouteDeviationEnumeration", "VehicleData.RouteDeviation exact candidate type is RouteDeviationEnumeration")
    enum_simple_types = schema_names(enum_tree, "simpleType")
    require("RouteDeviationEnumeration" in enum_simple_types, "RouteDeviationEnumeration exists in candidate Enums V2.4")
    require("RouteDirectionEnumeration" in enum_simple_types, "PDF-printed RouteDirectionEnumeration also exists in candidate Enums V2.4")
    deviation_values = enum_tree.xpath(
        "//xs:simpleType[@name='RouteDeviationEnumeration']/xs:restriction/xs:enumeration/@value", namespaces=NS
    )
    direction_values = enum_tree.xpath(
        "//xs:simpleType[@name='RouteDirectionEnumeration']/xs:restriction/xs:enumeration/@value", namespaces=NS
    )
    require(deviation_values == ["onroute", "offroute", "unknown"], "RouteDeviationEnumeration values are onroute/offroute/unknown")
    require(direction_values == ["Forward", "Backward", "Clockwise", "Counterclockwise", "Other"], "RouteDirectionEnumeration retains its distinct direction values")
    deviation_probe = compile_probe('  <xs:element name="EV115.RouteDeviation" type="RouteDeviationEnumeration"/>')
    validate_text(deviation_probe, "EV115.RouteDeviation", "onroute", True)
    validate_text(deviation_probe, "EV115.RouteDeviation", "Forward", False)

    # TVS002-payload: exact selected families and full response documents.
    # This diagnostic predicate is a test model, NOT a runtime implementation.
    families = [
        ("2.1", "1.0", "1.0", "f6497e6469b82ee19b185c4de749d13a7ca60bed",
         "194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c", "a9bea5bc73003ed91ded8519db06c32c4067831d", False),
        ("2.2", "2.2", "2.2", "5a4be2b2ba66860f035777ec0458dba0790880e1",
         "468fee6d177e7185dbcd5d3f90cfb114e29e01ae", "2a23b512379b18e8f122ac1272cef8229fb86283", True),
        ("2.3", "2.2", "2.2", "b17591c5b067254dd3e2260f3ef2acd2e18394a9",
         "468fee6d177e7185dbcd5d3f90cfb114e29e01ae", "2a23b512379b18e8f122ac1272cef8229fb86283", True),
        ("2.4", "2.4", "2.4", EXPECTED_GIT_BLOBS[SERVICE.name],
         EXPECTED_GIT_BLOBS[COMMON.name], EXPECTED_GIT_BLOBS[ENUMS.name], True),
    ]
    vehicle_root = "TicketValidationService.GetVehicleDataResponse"
    expected_path = f"/{vehicle_root}/VehicleData/RouteDeviation"
    allowed = {"onroute", "offroute", "unknown"}
    directions = {"Forward", "Backward", "Clockwise", "Counterclockwise", "Other"}

    for version, cv, ev, sb, cb, eb, has_direction in families:
        label = f"TVS002-payload {version}"
        service = ROOT / f"IBIS-IP_TicketValidationService_V{version}.xsd"
        common = ROOT / f"IBIS-IP_common_V{cv}.xsd"
        enums = ROOT / f"IBIS-IP_Enumerations_V{ev}.xsd"
        for file, pin in ((service, sb), (common, cb), (enums, eb)):
            require(git_blob_sha(file.read_bytes()) == pin, f"{label} exact blob {file.name}")
        st = etree.parse(str(service))
        et = etree.parse(str(enums))
        require(st.xpath("/xs:schema/xs:include/@schemaLocation", namespaces=NS) ==
                [common.name, enums.name], f"{label} exact include route")
        field = st.xpath("/xs:schema/xs:complexType[@name='TicketValidationService.VehicleDataStructure']/xs:sequence/xs:element[@name='RouteDeviation']", namespaces=NS)
        require(len(field) == 1 and field[0].get("type") == "RouteDeviationEnumeration" and
                field[0].get("minOccurs") == "0", f"{label} optional exact deviation type")
        dv = set(et.xpath("/xs:schema/xs:simpleType[@name='RouteDeviationEnumeration']/xs:restriction/xs:enumeration/@value", namespaces=NS))
        dr = set(et.xpath("/xs:schema/xs:simpleType[@name='RouteDirectionEnumeration']/xs:restriction/xs:enumeration/@value", namespaces=NS))
        require(dv == allowed and dr == (directions if has_direction else set()), f"{label} exact non-interchangeable value sets")
        schema = etree.XMLSchema(st)

        def payload(value=None, *, vehicle_ref=True, root=vehicle_root, extra=""):
            field_xml = "" if value is None else f"<RouteDeviation>{value}</RouteDeviation>"
            ref = "<VehicleRef><Value>vehicle1</Value></VehicleRef>" if vehicle_ref else ""
            return (f"<{root}><VehicleData><TimeStamp><Value>2026-11-28T12:00:00Z</Value></TimeStamp>"
                    f"{ref}{field_xml}{extra}</VehicleData></{root}>")

        def check(xml, valid, advisory, case):
            doc = etree.fromstring(xml.encode())
            actual = schema.validate(doc)
            errors = list(schema.error_log)
            # Strictly decisive enumeration error at exact global response path.
            value = doc.findtext("./VehicleData/RouteDeviation")
            predicate = (not actual and has_direction and version != "2.3" and doc.tag == vehicle_root and
                         value in dr - dv and len(errors) == 1 and
                         errors[0].type_name == "SCHEMAV_CVC_ENUMERATION_VALID" and
                         errors[0].path == expected_path)
            require(actual is valid, f"{label} {case} normative {'valid' if valid else 'invalid'}")
            require(predicate is advisory, f"{label} {case} diagnostic model {'match' if advisory else 'no match'}")

        check(payload(), True, False, "omitted optional deviation")
        for value in sorted(allowed):
            check(payload(value), True, False, value)
        for value in sorted(directions):
            check(payload(value), False, has_direction and version != "2.3", value)
        for value in ("Onroute", "forward", "NOT_A_ROUTE_DEVIATION", ""):
            check(payload(value), False, False, repr(value))
        check(payload("Forward", vehicle_ref=False), False, False, "unrelated required field missing")
        check(payload("Forward", root="TicketValidationService.GetCurrentLineResponse"), False, False, "wrong root")
        check(payload("onroute", extra="<Unexpected/>"), False, False, "unrelated structure error")
        check(f"<{vehicle_root}><OperationErrorMessage><Value>test</Value></OperationErrorMessage></{vehicle_root}>",
              True, False, "valid error response branch")
    # Official V2.3 routes to the V2.2 lane above; the separate V2.3-named
    # candidate is tested independently and excluded from this advisory scope.


    # DRTVS21-001: both CurrentTripRef occurrences use exact NMTOKEN.
    tariff_trip_type = service_tree.xpath(
        "string(//xs:complexType[@name='TicketValidationService.CurrentTariffStopDataStructure']"
        "/xs:sequence/xs:element[@name='CurrentTripRef']/@type)", namespaces=NS
    )
    require(tariff_trip_type == "IBIS-IP.NMTOKEN", "CurrentTariffStop CurrentTripRef exact type is IBIS-IP.NMTOKEN")
    common_complex_types = schema_names(common_tree, "complexType")
    require("IBIS-IP.NMTOKEN" in common_complex_types, "IBIS-IP.NMTOKEN exists in candidate Common V2.4")
    require("IBIS-IP.NMToken" not in common_complex_types, "PDF spelling IBIS-IP.NMToken is absent from candidate Common V2.4")
    expect_probe_compile_failure('  <xs:element name="EV115.BadNMToken" type="IBIS-IP.NMToken"/>', "IBIS-IP.NMToken")

    # DRTVS21-002: exact CurrentLineData type identifier.
    current_line_type = service_tree.xpath(
        "string(//xs:complexType[@name='TicketValidationService.GetCurrentLineResponseStructure']"
        "/xs:choice/xs:element[@name='CurrentLineData']/@type)", namespaces=NS
    )
    require(current_line_type == "TicketValidationService.CurrentLineDataStructure", "CurrentLineData exact candidate response type is TicketValidationService.CurrentLineDataStructure")
    require("TicketValidationServiceCurrentLineData" not in service_complex_types, "PDF missing-dot CurrentLine form is not an exact candidate service complex type")

    # TVS-003: CurrentTariffStop rename boundary remains executable.
    new_root = "TicketValidationService.GetCurrentTariffStopResponse"
    stale_root = "TicketValidationService.GetCurrentStopPointResponse"
    require(new_root in global_elements, "CurrentTariffStop response global root exists")
    require(stale_root not in global_elements, "stale CurrentStopPoint response global root is absent")
    valid_new = (
        "<TicketValidationService.GetCurrentTariffStopResponse>"
        "<OperationErrorMessage><Value>test</Value></OperationErrorMessage>"
        "</TicketValidationService.GetCurrentTariffStopResponse>"
    )
    invalid_old = (
        "<TicketValidationService.GetCurrentStopPointResponse>"
        "<OperationErrorMessage><Value>test</Value></OperationErrorMessage>"
        "</TicketValidationService.GetCurrentStopPointResponse>"
    )
    validate_xml(exact_schema, valid_new, True, "candidate CurrentTariffStop response")
    validate_xml(exact_schema, invalid_old, False, "stale CurrentStopPoint response")

    # TVS003-rename: full payload controls, exact scope and test-only
    # counterfactual name substitution; NEVER modify the normative input/result.
    old_root = "TicketValidationService.GetCurrentStopPointResponse"
    new_root = "TicketValidationService.GetCurrentTariffStopResponse"
    old_data, new_data = "CurrentStopPointData", "CurrentTariffStopData"
    old_stop, new_stop = "CurrentStopPoint", "CurrentTariffStop"
    stop_body = (
        "<StopIndex><Value>1</Value></StopIndex><StopRef><Value>stop1</Value></StopRef>"
        "<StopName><Value>Test stop</Value><Language>en</Language></StopName>"
        "<DisplayContent><LineInformation><LineRef><Value>line1</Value></LineRef></LineInformation>"
        "<Destination><DestinationRef><Value>dest1</Value></DestinationRef></Destination></DisplayContent>"
    )
    timestamp = "<TimeStamp><Value>2026-11-28T12:00:00Z</Value></TimeStamp>"
    error_body = "<OperationErrorMessage><Value>test</Value></OperationErrorMessage>"
    for version, cv, ev, sb, cb, eb, _ in families:
        label = f"TVS003-rename {version}"
        service = ROOT / f"IBIS-IP_TicketValidationService_V{version}.xsd"
        common = ROOT / f"IBIS-IP_common_V{cv}.xsd"
        enums = ROOT / f"IBIS-IP_Enumerations_V{ev}.xsd"
        for file, pin in ((service, sb), (common, cb), (enums, eb)):
            require(git_blob_sha(file.read_bytes()) == pin, f"{label} exact blob {file.name}")
        st = etree.parse(str(service))
        schema = etree.XMLSchema(st)
        historical = version == "2.1"
        eligible = version in ("2.2", "2.4") # official 2.3 uses exact 2.2; named candidate excluded
        good_root, bad_root = (old_root, new_root) if historical else (new_root, old_root)
        good_data, bad_data = (old_data, new_data) if historical else (new_data, old_data)
        good_stop, bad_stop = (old_stop, new_stop) if historical else (new_stop, old_stop)
        names = set(st.xpath("/xs:schema/xs:element/@name", namespaces=NS))
        types = set(st.xpath("/xs:schema/xs:complexType/@name", namespaces=NS))
        require(good_root in names and bad_root not in names, f"{label} exact root boundary")
        require(good_root + "Structure" in types and bad_root + "Structure" not in types,
                f"{label} exact response type boundary")
        require("TicketValidationService." + good_data + "Structure" in types and
                "TicketValidationService." + bad_data + "Structure" not in types,
                f"{label} exact data type boundary")
        group = st.xpath("/xs:schema/xs:group[@name='TicketValidationServiceOperations']/xs:sequence/xs:element/@name", namespaces=NS)
        require(good_root in group and bad_root not in group, f"{label} exact group name boundary")

        def response(root=good_root, data=good_data, stop=good_stop, content=stop_body, stamp=timestamp):
            return f"<{root}><{data}>{stamp}<{stop}>{content}</{stop}></{data}></{root}>"
        def err(root):
            return f"<{root}>{error_body}</{root}>"

        def check_rename(xml, valid, advisory, case):
            doc = etree.fromstring(xml.encode())
            actual = schema.validate(doc)
            errors = list(schema.error_log)
            # Counterfactual is only a test oracle for a specific stale name;
            # never a validator repair or accepted alias.
            match = False
            if eligible and not actual and len(errors) == 1:
                error = errors[0]
                probe = etree.fromstring(xml.encode())
                if (doc.tag == old_root and error.type_name == "SCHEMAV_CVC_ELT_1"
                        and error.path == "/" + old_root):
                    probe.tag = new_root
                    match = schema.validate(probe)
                elif (doc.tag == new_root and len(doc) == 1 and doc[0].tag == old_data
                      and error.type_name == "SCHEMAV_ELEMENT_CONTENT"
                      and error.path == f"/{new_root}/{old_data}"
                      and new_data in error.message):
                    probe[0].tag = new_data
                    match = schema.validate(probe)
            require(actual is valid, f"{label} {case} normative {'valid' if valid else 'invalid'}")
            require(match is advisory, f"{label} {case} diagnostic model {'match' if advisory else 'no match'}")

        check_rename(response(), True, False, "correct full data response")
        check_rename(err(good_root), True, False, "correct error response")
        check_rename(err(bad_root), False, eligible, "stale or future root error response")
        check_rename(response(root=bad_root), False, eligible, "stale or future root only")
        check_rename(response(data=bad_data), False, eligible, "stale or future data wrapper only")
        check_rename(response(stop=bad_stop), False, False, "wrong nested stop name")
        check_rename(response(root=bad_root, data=bad_data), False, False, "two wrong names")
        check_rename(response(root=bad_root, content=""), False, False, "wrong root malformed stop")
        check_rename(response(data=bad_data, stamp=""), False, False, "wrong data missing timestamp")
        check_rename(response(content=""), False, False, "correct names malformed stop")
        check_rename(response(root="TicketValidationService.GetCurrentLineResponse"), False, False, "unrelated root")
        check_rename(f"<{bad_root}/>", False, False, "empty wrong root")
        check_rename(f"<{good_root}/>", False, False, "empty correct root")

    print("PASSED: EV-115 candidate/integration TVS V2.4 structure and behavior confirmed")
    print("GUARD: do not report this PASS as official-release V2.4 XSD conformance")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
