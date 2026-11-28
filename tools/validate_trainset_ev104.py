#!/usr/bin/env python3
"""Executable evidence for EV-104 TrainSet modelling findings.

TSM-002 is tested as an actual V2.2 operation-group/global-root mismatch.
TSD-003 is tested as dual typing by context: the operation group binds the
Subscribe*Response names to SubscribeResponseStructure while the global roots
bind the same names to the corresponding Retrieve*ResponseStructure.

No schema is changed by this harness.
"""

from __future__ import annotations

import tempfile
from pathlib import Path

from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
XS = "http://www.w3.org/2001/XMLSchema"
NS = {"xs": XS}


def parse_xsd(name: str) -> etree._ElementTree:
    return etree.parse(str(ROOT / name))


def compile_xsd(name: str) -> etree.XMLSchema:
    return etree.XMLSchema(parse_xsd(name))


def validate(schema: etree.XMLSchema, xml: str, expected: bool, label: str) -> bool:
    doc = etree.fromstring(xml.encode("utf-8"))
    actual = bool(schema.validate(doc))
    if actual == expected:
        print(f"OK  {label} (expected {'valid' if expected else 'invalid'})")
        if not actual and schema.error_log.last_error is not None:
            print(f"    evidence: {schema.error_log.last_error}")
        return True
    print(f"ERR {label}: expected {'valid' if expected else 'invalid'}, got {'valid' if actual else 'invalid'}")
    if schema.error_log.last_error is not None:
        print(f"    {schema.error_log.last_error}")
    return False


def temp_harness(include_name: str, body: str) -> tuple[tempfile.TemporaryDirectory, Path]:
    tmp = tempfile.TemporaryDirectory(prefix="vdv301_ev104_")
    tmp_path = Path(tmp.name)
    for xsd in ROOT.glob("*.xsd"):
        target = tmp_path / xsd.name
        try:
            target.symlink_to(xsd.resolve())
        except OSError:
            target.write_bytes(xsd.read_bytes())
    harness = tmp_path / "harness.xsd"
    harness.write_text(
        f'''<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="{XS}" elementFormDefault="qualified" attributeFormDefault="unqualified">
  <xs:include schemaLocation="{include_name}"/>
  {body}
</xs:schema>
''',
        encoding="utf-8",
    )
    return tmp, harness


def management_composition_element(name: str) -> str:
    return f'''<{name}>
    <SingleCoach>
      <CoachNumber><Value>coach-1</Value></CoachNumber>
      <FrontCabin><Value>A</Value></FrontCabin>
      <RearCabin><Value>B</Value></RearCabin>
      <CoachPositionInTrainSet><Value>1</Value></CoachPositionInTrainSet>
      <CoachState>Master</CoachState>
    </SingleCoach>
  </{name}>'''


def management_group_payload(last_name: str) -> str:
    return f'''<TestTrainSetManagementOperations>
  <TrainSetManagementService.SetSlaveModeRequest>
    <CoachNumberOfMaster><Value>coach-1</Value></CoachNumberOfMaster>
  </TrainSetManagementService.SetSlaveModeRequest>
  <TrainSetManagementService.SetSlaveModeResponse>
    <OperationErrorMessage><Value>example</Value></OperationErrorMessage>
  </TrainSetManagementService.SetSlaveModeResponse>
  <TrainSetManagementService.SetNeutralModeRequest/>
  <TrainSetManagementService.SetNeutralModeResponse>
    <OperationErrorMessage><Value>example</Value></OperationErrorMessage>
  </TrainSetManagementService.SetNeutralModeResponse>
  {management_composition_element(last_name)}
</TestTrainSetManagementOperations>'''


def run_tsm002() -> int:
    failures = 0
    filename = "IBIS-IP_TrainSetManagementService_V2.2.xsd"
    tree = parse_xsd(filename)
    schema = etree.XMLSchema(tree)
    print("\nTSM-002 - TrainSetManagementService V2.2")
    print(f"OK  compiled {filename}")

    global_elements = {
        node.get("name"): node.get("type")
        for node in tree.xpath("/xs:schema/xs:element", namespaces=NS)
    }
    group_elements = {
        node.get("name"): node.get("type")
        for node in tree.xpath(
            "/xs:schema/xs:group[@name='TrainSetManagementServiceOperations']//xs:element",
            namespaces=NS,
        )
    }

    checks = [
        ("TrainSetManagementService.GetTrainSetCompositionResponse" in global_elements,
         "corrected GetTrainSetCompositionResponse exists as global root"),
        ("TrainSetManagementService.GetTrainSetComposition" not in global_elements,
         "stale GetTrainSetComposition does not exist as global root"),
        ("TrainSetManagementService.GetTrainSetComposition" in group_elements,
         "operation group still contains stale GetTrainSetComposition"),
        ("TrainSetManagementService.GetTrainSetCompositionResponse" not in group_elements,
         "operation group does not contain corrected GetTrainSetCompositionResponse"),
    ]
    for ok, label in checks:
        print(("OK  " if ok else "ERR ") + label)
        failures += 0 if ok else 1

    corrected_global = management_composition_element(
        "TrainSetManagementService.GetTrainSetCompositionResponse"
    )
    if not validate(schema, corrected_global, True, "corrected global response root validates"):
        failures += 1

    stale_global = management_composition_element(
        "TrainSetManagementService.GetTrainSetComposition"
    )
    if not validate(schema, stale_global, False, "stale old name is not a global response root"):
        failures += 1

    tmp, harness_path = temp_harness(
        filename,
        '''<xs:element name="TestTrainSetManagementOperations">
  <xs:complexType>
    <xs:group ref="TrainSetManagementServiceOperations"/>
  </xs:complexType>
</xs:element>''',
    )
    try:
        group_schema = etree.XMLSchema(etree.parse(str(harness_path)))
        print("OK  operation-group harness compiled")
        if not validate(
            group_schema,
            management_group_payload("TrainSetManagementService.GetTrainSetComposition"),
            True,
            "operation group accepts stale old composition element name",
        ):
            failures += 1
        if not validate(
            group_schema,
            management_group_payload("TrainSetManagementService.GetTrainSetCompositionResponse"),
            False,
            "operation group rejects corrected composition response name",
        ):
            failures += 1
    finally:
        tmp.cleanup()

    if failures == 0:
        print("PASSED: TSM-002 executable operation-group/global-root mismatch confirmed")
    return failures


def run_tsd003() -> int:
    failures = 0
    filename = "IBIS-IP_TrainSetDataService_V2.2.xsd"
    tree = parse_xsd(filename)
    schema = etree.XMLSchema(tree)
    print("\nTSD-003 - TrainSetDataService V2.2")
    print(f"OK  compiled {filename}")

    global_elements = {
        node.get("name"): node.get("type")
        for node in tree.xpath("/xs:schema/xs:element", namespaces=NS)
    }
    group_elements = {
        node.get("name"): node.get("type")
        for node in tree.xpath(
            "/xs:schema/xs:group[@name='TrainSetDataServiceOperations']//xs:element",
            namespaces=NS,
        )
    }

    expected = {
        "TrainSetDataService.SubscribeTripRefResponse": (
            "TrainSetDataService.RetrieveTripRefResponseStructure",
            "SubscribeResponseStructure",
        ),
        "TrainSetDataService.SubscribeTripInformationResponse": (
            "TrainSetDataService.RetrieveTripInformationResponseStructure",
            "SubscribeResponseStructure",
        ),
    }

    for name, (global_type, group_type) in expected.items():
        ok_global = global_elements.get(name) == global_type
        ok_group = group_elements.get(name) == group_type
        print(("OK  " if ok_global else "ERR ") + f"global {name} -> {global_elements.get(name)!r}")
        print(("OK  " if ok_group else "ERR ") + f"group  {name} -> {group_elements.get(name)!r}")
        failures += 0 if ok_global else 1
        failures += 0 if ok_group else 1

    data_event = '''<TrainSetDataService.SubscribeTripRefResponse>
  <TripRef><Value>trip-1</Value></TripRef>
</TrainSetDataService.SubscribeTripRefResponse>'''
    if not validate(schema, data_event, True, "global SubscribeTripRefResponse accepts Retrieve-style data event"):
        failures += 1

    ack_as_global_ref = '''<TrainSetDataService.SubscribeTripRefResponse>
  <Active><Value>true</Value></Active>
</TrainSetDataService.SubscribeTripRefResponse>'''
    if not validate(schema, ack_as_global_ref, False, "global SubscribeTripRefResponse rejects generic Subscribe acknowledgement"):
        failures += 1

    ack_as_global_info = '''<TrainSetDataService.SubscribeTripInformationResponse>
  <Active><Value>true</Value></Active>
</TrainSetDataService.SubscribeTripInformationResponse>'''
    if not validate(schema, ack_as_global_info, False, "global SubscribeTripInformationResponse rejects generic Subscribe acknowledgement"):
        failures += 1

    tmp, harness_path = temp_harness(
        filename,
        '''<xs:element name="TestTripRefSubscribeAcknowledgement" type="SubscribeResponseStructure"/>
<xs:element name="TestTripInformationSubscribeAcknowledgement" type="SubscribeResponseStructure"/>''',
    )
    try:
        ack_schema = etree.XMLSchema(etree.parse(str(harness_path)))
        print("OK  generic SubscribeResponseStructure acknowledgement harness compiled")
        ack_ref = '''<TestTripRefSubscribeAcknowledgement>
  <Active><Value>true</Value></Active>
</TestTripRefSubscribeAcknowledgement>'''
        ack_info = '''<TestTripInformationSubscribeAcknowledgement>
  <Active><Value>true</Value></Active>
</TestTripInformationSubscribeAcknowledgement>'''
        if not validate(ack_schema, ack_ref, True, "SubscribeResponseStructure accepts TripRef immediate acknowledgement shape"):
            failures += 1
        if not validate(ack_schema, ack_info, True, "SubscribeResponseStructure accepts TripInformation immediate acknowledgement shape"):
            failures += 1
    finally:
        tmp.cleanup()


    # TSD-003 locator/boundary hardening: complete positive event controls
    # and exercise the real local group, not just a synthetic type alias.
    def wrap(name: str, content: str) -> str:
        return f"<{name}>{content}</{name}>"

    def value(name: str, content: str) -> str:
        return wrap(name, wrap("Value", content))

    def stop(index: int) -> str:
        return wrap("StopPoint", value("StopIndex", str(index)) +
                    value("StopRef", f"stop-{index}") +
                    wrap("StopName", wrap("Value", f"Stop {index}") + wrap("Language", "en")) +
                    wrap("DisplayContent", wrap("LineInformation", value("LineRef", "line-1")) +
                         wrap("Destination", value("DestinationRef", "dest-1"))))

    trip_ref = value("TripRef", "trip-1")
    trip_info = wrap("TripInformation", trip_ref + wrap("StopSequence", stop(1) + stop(2)))
    ack = value("Active", "true")
    prefix = "TrainSetDataService."
    for data, event in (("TripRef", trip_ref), ("TripInformation", trip_info)):
        if not validate(schema, wrap(prefix + "Subscribe" + data + "Response", event),
                        True, f"global Subscribe{data}Response accepts exact data event"):
            failures += 1
        if not validate(schema, wrap(prefix + "Retrieve" + data + "Response", event),
                        True, f"matching Retrieve{data}Response accepts identical data body"):
            failures += 1
    if not validate(schema, wrap("SubscribeResponse", ack), True,
                    "separate generic global SubscribeResponse accepts acknowledgement"):
        failures += 1
    if not validate(schema, wrap("SubscribeResponse", trip_ref), False,
                    "generic global SubscribeResponse rejects data event"):
        failures += 1
    if not validate(schema, wrap(prefix + "SubscribeTripInformationResponse", trip_ref),
                    False, "global TripInformation event rejects TripRef-only body (TSD-004 control)"):
        failures += 1

    tmp, harness_path = temp_harness(
        filename,
        """<xs:element name="TestTrainSetDataOperations">
  <xs:complexType><xs:group ref="TrainSetDataServiceOperations"/></xs:complexType>
</xs:element>""",
    )
    try:
        group_schema = etree.XMLSchema(etree.parse(str(harness_path)))
        def group_payload(ref_response: str, info_response: str) -> str:
            coach = value("CoachNumber", "2")
            subscription = value("Client-IP-Address", "192.0.2.1") + coach
            members = [
                ("RetrieveTripRefRequest", coach), ("RetrieveTripRefResponse", trip_ref),
                ("RetrieveTripInformationRequest", coach), ("RetrieveTripInformationResponse", trip_info),
                ("SubscribeTripRefRequest", subscription), ("SubscribeTripRefResponse", ref_response),
                ("SubscribeTripInformationRequest", subscription), ("SubscribeTripInformationResponse", info_response),
                ("UnsubscribeTripRefRequest", subscription), ("UnsubscribeTripRefResponse", ack),
                ("UnsubscribeTripInformationRequest", subscription), ("UnsubscribeTripInformationResponse", ack),
            ]
            return wrap("TestTrainSetDataOperations", "".join(wrap(prefix + name, content) for name, content in members))
        for ref_response, info_response, expected_valid, label in (
            (ack, ack, True, "actual TSD group accepts both immediate acknowledgements"),
            (trip_ref, ack, False, "actual TSD group rejects TripRef event in local ack slot"),
            (ack, trip_info, False, "actual TSD group rejects TripInformation event in local ack slot"),
        ):
            if not validate(group_schema, group_payload(ref_response, info_response), expected_valid, label):
                failures += 1
    finally:
        tmp.cleanup()

    if failures == 0:
        print("PASSED: TSD-003 dual response typing by context confirmed")
        print("NOTE: evidence supports contextual modelling / resolver requirement, not an automatic XSD defect classification")
    return failures



def run_tsm002_boundary() -> int:
    """Compare exact historical closures, real local declarations and global roots."""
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

    def check(ok, label):
        nonlocal failures
        print(("OK  " if ok else "ERR ") + "TSM002-boundary: " + label)
        failures += not ok

    for version, files in pins.items():
        for filename, expected in files:
            raw = (ROOT / filename).read_bytes()
            actual = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
            check(actual == expected, f"V{version} exact Git blob {filename}")
        filename = files[0][0]
        tree = parse_xsd(filename)
        globals_ = {e.get("name"): e.get("type") for e in tree.xpath("/xs:schema/xs:element", namespaces=NS)}
        group = tree.xpath("/xs:schema/xs:group[@name='TrainSetManagementServiceOperations']/xs:sequence/xs:element", namespaces=NS)
        local = [e for e in group if e.get("name") == old]
        expected_global = old if version == "2.1" else corrected
        absent_global = corrected if version == "2.1" else old
        check(globals_.get(expected_global) == response_type and absent_global not in globals_,
              f"V{version} exact global response name/type")
        check(len(local) == 1 and local[0].get("type") == response_type and local[0].get("ref") is None
              and not any(e.get("name") == corrected for e in group),
              f"V{version} old locally named member, same response type, not a global ref")
        check((expected_global != old) == (version == "2.2"),
              f"V{version} predecessor/affected distinction")

        def composition(name):
            xml = management_composition_element(name)
            return xml.replace("<SingleCoach>", "").replace("</SingleCoach>", "") if version == "2.1" else xml

        def group_payload(name):
            xml = management_group_payload(name)
            return xml.replace("<SingleCoach>", "").replace("</SingleCoach>", "") if version == "2.1" else xml

        schema = compile_xsd(filename)
        check(schema.validate(etree.fromstring(composition(expected_global).encode())),
              f"V{version} standalone expected global root accepted")
        node = etree.fromstring(composition(absent_global).encode())
        invalid = not schema.validate(node)
        error = schema.error_log.last_error
        check(invalid and error is not None and error.type_name == "SCHEMAV_CVC_ELT_1"
              and absent_global in error.message,
              f"V{version} wrong standalone name rejected for missing global declaration")
        tmp, harness = temp_harness(filename, """<xs:element name="TestTrainSetManagementOperations">
  <xs:complexType><xs:group ref="TrainSetManagementServiceOperations"/></xs:complexType>
</xs:element>""")
        try:
            group_schema = etree.XMLSchema(etree.parse(str(harness)))
            check(group_schema.validate(etree.fromstring(group_payload(old).encode())),
                  f"V{version} actual local group accepts old member")
            invalid = not group_schema.validate(etree.fromstring(group_payload(corrected).encode()))
            error = group_schema.error_log.last_error
            check(invalid and error is not None and error.type_name == "SCHEMAV_ELEMENT_CONTENT"
                  and corrected in error.message and old in error.message,
                  f"V{version} actual local group rejects corrected member and expects old member")
        finally:
            tmp.cleanup()
    if not failures:
        print("PASSED: TSM-002 exact predecessor and affected local/global boundary")
    return failures


def main() -> int:
    failures = run_tsm002() + run_tsm002_boundary() + run_tsd003()
    if failures:
        print(f"\nFAILED: {failures} EV-104 check(s) did not match expectation")
        return 1
    print("\nPASSED: EV-104 TrainSet evidence completed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
