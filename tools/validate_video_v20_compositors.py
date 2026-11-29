#!/usr/bin/env python3
"""Executable evidence for EV-103 video-service compositor findings.

This harness does not modify or reinterpret the VDV301 schemas. It validates
minimal XSD-shaped positive samples and PDF-shaped multi-field samples against
the exact selected V2.0 schemas. The VideoRecording V2.4 candidate is used only
as an explanatory control and remains candidate/integration authority.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from pathlib import Path

from lxml import etree


ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Case:
    name: str
    xml: str
    expected_valid: bool


def compile_schema(filename: str) -> etree.XMLSchema:
    return etree.XMLSchema(etree.parse(str(ROOT / filename)))


def check(schema: etree.XMLSchema, case: Case) -> bool:
    doc = etree.fromstring(case.xml.encode("utf-8"))
    valid = bool(schema.validate(doc))
    if valid == case.expected_valid:
        expectation = "valid" if case.expected_valid else "invalid"
        print(f"OK  {case.name} (expected {expectation})")
        if not valid and schema.error_log.last_error is not None:
            print(f"    evidence: {schema.error_log.last_error}")
        return True

    expectation = "valid" if case.expected_valid else "invalid"
    print(f"ERR {case.name} (expected {expectation}, got {'valid' if valid else 'invalid'})")
    if schema.error_log.last_error is not None:
        print(f"    {schema.error_log.last_error}")
    return False


def live_cases() -> list[Case]:
    return [
        Case(
            "VLS-002 single StreamID allowed by xs:choice",
            """<VideoLiveService.ListAllLiveStreamsResponse>
  <ListAllLiveStreamsData>
    <StreamID><Value>1</Value></StreamID>
  </ListAllLiveStreamsData>
</VideoLiveService.ListAllLiveStreamsResponse>""",
            True,
        ),
        Case(
            "VLS-002 PDF-shaped StreamID+CameraName+rtspURI rejected",
            """<VideoLiveService.ListAllLiveStreamsResponse>
  <ListAllLiveStreamsData>
    <StreamID><Value>1</Value></StreamID>
    <CameraName><Value>Front camera</Value></CameraName>
    <rtspURI><Value>rtsp://192.0.2.10/live</Value></rtspURI>
  </ListAllLiveStreamsData>
</VideoLiveService.ListAllLiveStreamsResponse>""",
            False,
        ),
        Case(
            "VLS-002 complete PDF-shaped LiveStreamData rejected",
            """<VideoLiveService.ListAllLiveStreamsResponse>
  <ListAllLiveStreamsData>
    <StreamID><Value>1</Value></StreamID>
    <CameraName><Value>Front camera</Value></CameraName>
    <CameraType><Value>Interior</Value></CameraType>
    <CameraCurrentState>Connected</CameraCurrentState>
    <rtspURI><Value>rtsp://192.0.2.10/live</Value></rtspURI>
    <VideoWidth><Value>1920</Value></VideoWidth>
    <VideoHeight><Value>1080</Value></VideoHeight>
    <VideoCodec>H264</VideoCodec>
    <FramesPerSecond><Value>25</Value></FramesPerSecond>
    <Bitrate><Value>4000000</Value></Bitrate>
    <Mirrored><Value>false</Value></Mirrored>
    <Flipped><Value>false</Value></Flipped>
    <Rotation><Value>0</Value></Rotation>
    <Quality><Value>100</Value></Quality>
  </ListAllLiveStreamsData>
</VideoLiveService.ListAllLiveStreamsResponse>""",
            False,
        ),
    ]


def recording_v20_cases() -> list[Case]:
    return [
        Case(
            "VRS-003 V2.0 single State allowed by xs:choice",
            """<VideoRecordingService.GetVideoRecordingStateResponse>
  <State>RRM</State>
</VideoRecordingService.GetVideoRecordingStateResponse>""",
            True,
        ),
        Case(
            "VRS-003 V2.0 State+AlarmArchiveFillLevel rejected",
            """<VideoRecordingService.GetVideoRecordingStateResponse>
  <State>RRM</State>
  <AlarmArchiveFillLevel><Value>50</Value></AlarmArchiveFillLevel>
</VideoRecordingService.GetVideoRecordingStateResponse>""",
            False,
        ),
        Case(
            "VRS-003 V2.0 State+StartStopMode rejected",
            """<VideoRecordingService.GetVideoRecordingStateResponse>
  <State>RRM</State>
  <StartStopMode>IBIS-IP</StartStopMode>
</VideoRecordingService.GetVideoRecordingStateResponse>""",
            False,
        ),
    ]


def recording_v24_control_cases() -> list[Case]:
    return [
        Case(
            "VRS-003 V2.4 candidate control accepts grouped state fields",
            """<VideoRecordingService.GetVideoRecordingStateResponse>
  <VideoRecordingState>
    <State>RRM</State>
    <AlarmArchiveFillLevel><Value>50</Value></AlarmArchiveFillLevel>
    <StartStopMode>IBIS-IP</StartStopMode>
  </VideoRecordingState>
</VideoRecordingService.GetVideoRecordingStateResponse>""",
            True,
        ),
    ]


def recording_response_matrix(candidate: bool) -> list[Case]:
    """Test-only structural controls for all six global roots sharing the type.

    These are XSD checks, not operation/state-machine conformance or a runtime
    advisory matcher. The candidate lane is explicitly separate.
    """
    cases = []
    for operation, value in (
        ("StartRecordingRRM", "RRM"),
        ("StartRecordingERM", "ERM"),
        ("PauseRecordingRRM", "PAUSE"),
        ("StopRecording", "OFF"),
        ("ForceStopRecording", "OFF"),
        ("GetVideoRecordingState", "RRM"),
    ):
        tag = f"VideoRecordingService.{operation}Response"
        state = f"<State>{value}</State>"
        fill = "<AlarmArchiveFillLevel><Value>50</Value></AlarmArchiveFillLevel>"
        error = "<OperationErrorMessage><Value>example</Value></OperationErrorMessage>"
        mode = "<StartStopMode>IBIS-IP</StartStopMode>"
        nested = lambda value: f"<VideoRecordingState>{value}</VideoRecordingState>"
        if candidate:
            version = "V2.4 candidate"
            shapes = (
                ("nested mandatory State only", nested(state), True),
                ("nested State and optional peers", nested(state + fill + mode), True),
                ("outer error only", error, True),
                ("both outer alternatives", nested(state) + error, False),
                ("nested missing mandatory State", nested(fill + mode), False),
                ("legacy flat State", state, False),
                ("nested wrong sequence order", nested(fill + state), False),
                ("empty outer choice", "", False),
            )
        else:
            version = "V2.0 official"
            shapes = (
                ("State alone", state, True),
                ("fill alone", fill, True),
                ("error alone", error, True),
                ("mode alone", mode, True),
                ("State plus fill", state + fill, False),
                ("State plus error", state + error, False),
                ("State plus both ordinary required PDF peers", state + fill + error, False),
                ("both PDF a/b alternatives", state + mode, False),
                ("empty choice", "", False),
                ("later nested shape", nested(state + fill + mode), False),
            )
        for label, payload, expected in shapes:
            cases.append(Case(f"VRS-003 matrix {version} {operation}: {label}",
                              f"<{tag}>{payload}</{tag}>", expected))
    return cases


def recording_pause_type_controls(candidate: bool) -> list[Case]:
    """VRS-005: exact type QName versus correctly named instance root.

    No normalization, schema modification, or operational interval assertion.
    Explicit xsi:type is a test control, not a required wire attribute.
    """
    lane = "V2.4 candidate" if candidate else "V2.0 official"
    root = "VideoRecordingService.PauseRecordingRRMRequest"
    exact, corrected = root + "Struture", root + "Structure"
    payload = "<PauseInterval><Value>30</Value></PauseInterval>"
    xsi = ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'

    def wrap(inner, tag=root, attrs=""):
        return f"<{tag}{attrs}>{inner}</{tag}>"

    shapes = [
        ("ordinary request root", wrap(payload), True),
        ("exact historical xsi:type", wrap(payload, attrs=xsi + f' xsi:type="{exact}"'), True),
        ("corrected nonexistent xsi:type", wrap(payload, attrs=xsi + f' xsi:type="{corrected}"'), False),
        ("historical type as root", wrap(payload, exact), False),
        ("corrected type as root", wrap(payload, corrected), False),
        ("missing interval", wrap(""), False),
        ("bare scalar instead of Common wrapper", wrap("<PauseInterval>30</PauseInterval>"), False),
        ("duplicate interval", wrap(payload + payload), False),
    ]
    return [Case(f"VRS-005 {lane}: {label}", xml, expected)
            for label, xml, expected in shapes]


def display_cases() -> list[Case]:
    return [
        Case(
            "VDS-002 single ViewID allowed by xs:choice",
            """<VideoDisplayService.ListViewCapabilitiesResponse>
  <ViewID><Value>1</Value></ViewID>
</VideoDisplayService.ListViewCapabilitiesResponse>""",
            True,
        ),
        Case(
            "VDS-002 PDF-shaped ViewID+ViewName+ViewType rejected",
            """<VideoDisplayService.ListViewCapabilitiesResponse>
  <ViewID><Value>1</Value></ViewID>
  <ViewName><Value>Front</Value></ViewName>
  <ViewType>Single</ViewType>
</VideoDisplayService.ListViewCapabilitiesResponse>""",
            False,
        ),
        Case(
            "VDS-003 single ViewID request allowed by xs:choice",
            """<VideoDisplayService.SetVideoViewRequest>
  <ViewID><Value>1</Value></ViewID>
</VideoDisplayService.SetVideoViewRequest>""",
            True,
        ),
        Case(
            "VDS-003 PDF-required ViewID+Timeout rejected",
            """<VideoDisplayService.SetVideoViewRequest>
  <ViewID><Value>1</Value></ViewID>
  <Timeout><Value>PT5S</Value></Timeout>
</VideoDisplayService.SetVideoViewRequest>""",
            False,
        ),
        Case(
            "VDS-004 SetVideoViewResponse single State allowed",
            """<VideoDisplayService.SetVideoViewResponse>
  <State>On</State>
</VideoDisplayService.SetVideoViewResponse>""",
            True,
        ),
        Case(
            "VDS-004 SetVideoViewResponse State+CurrentViewID rejected",
            """<VideoDisplayService.SetVideoViewResponse>
  <State>On</State>
  <CurrentViewID><Value>1</Value></CurrentViewID>
</VideoDisplayService.SetVideoViewResponse>""",
            False,
        ),
        Case(
            "VDS-004 GetDisplayStateResponse single State allowed",
            """<VideoDisplayService.GetDisplayStateResponse>
  <State>On</State>
</VideoDisplayService.GetDisplayStateResponse>""",
            True,
        ),
        Case(
            "VDS-004 GetDisplayStateResponse State+CurrentViewID rejected",
            """<VideoDisplayService.GetDisplayStateResponse>
  <State>On</State>
  <CurrentViewID><Value>1</Value></CurrentViewID>
</VideoDisplayService.GetDisplayStateResponse>""",
            False,
        ),
        Case(
            "VDS-004 SetNextViewIndexResponse single State allowed",
            """<VideoDisplayService.SetNextViewIndexResponse>
  <State>On</State>
</VideoDisplayService.SetNextViewIndexResponse>""",
            True,
        ),
        Case(
            "VDS-004 SetNextViewIndexResponse State+OperationErrorMessage rejected",
            """<VideoDisplayService.SetNextViewIndexResponse>
  <State>On</State>
  <OperationErrorMessage><Value>example</Value></OperationErrorMessage>
</VideoDisplayService.SetNextViewIndexResponse>""",
            False,
        ),
    ]



def vds002_disproof() -> int:
    """Test-only diagnostic oracle, not an SDK matcher; never mutate the XSD."""
    schema = compile_schema("IBIS-IP_VideoDisplayService_V2.0.xsd")
    tag = "VideoDisplayService.ListViewCapabilitiesResponse"
    vid = "<ViewID><Value>1</Value></ViewID>"
    name = "<ViewName><Value>Front</Value></ViewName>"
    view = "<ViewType>Single</ViewType>"
    enums = ("Single", "Dual", "Quad", "1plus5", "1plus7", "Nona", "Black", "Sequence")

    def wrap(content: str, root: str = tag) -> str:
        return f"<{root}>{content}</{root}>"

    # All checks are against the unchanged selected closure. The pair lane
    # proves the ordinary-required-member conflict independently of the
    # degenerate ViewType notation; it does not claim PDF optionality.
    def assess(xml: str) -> tuple[bool | None, bool]:
        try:
            doc = etree.fromstring(xml.encode("utf-8"))
        except etree.XMLSyntaxError:
            return None, False
        valid = bool(schema.validate(doc))
        errors = list(schema.error_log)
        if valid or doc.tag != tag or doc.attrib or (doc.text or "").strip():
            return valid, False
        children = list(doc)
        names = [c.tag for c in children]
        if names not in (["ViewID", "ViewName"], ["ViewID", "ViewName", "ViewType"]):
            return valid, False
        if any((c.tail or "").strip() for c in children):
            return valid, False
        if len(errors) != 1 or errors[0].type_name != "SCHEMAV_ELEMENT_CONTENT" or errors[0].path != f"/{tag}/ViewName":
            return valid, False
        for child in children:
            projected = etree.Element(tag)
            projected.append(etree.fromstring(etree.tostring(child, with_tail=False)))
            if not schema.validate(projected):
                return valid, False
        return valid, True

    cases = [
        ("single ViewID", wrap(vid), True, False),
        ("single ViewName", wrap(name), True, False),
        *[(f"single ViewType {e}", wrap(f"<ViewType>{e}</ViewType>"), True, False) for e in enums],
        ("ordinary mandatory pair", wrap(vid + name), False, True),
        ("mandatory pair plus Single", wrap(vid + name + view), False, True),
        *[(f"mandatory pair plus {e}", wrap(vid + name + f"<ViewType>{e}</ViewType>"), False, True) for e in enums[1:]],
        ("reversed pair", wrap(name + vid), False, False),
        ("missing ViewName", wrap(vid + view), False, False),
        ("missing ViewID", wrap(name + view), False, False),
        ("duplicate ViewID", wrap(vid + vid), False, False),
        ("duplicate ViewName", wrap(vid + name + name), False, False),
        ("duplicate ViewType", wrap(vid + name + view + view), False, False),
        ("unknown direct field", wrap(vid + name + "<Other/>"), False, False),
        ("empty response", wrap(""), False, False),
        ("invalid int value", wrap("<ViewID><Value>abc</Value></ViewID>" + name), False, False),
        ("invalid string wrapper", wrap(vid + "<ViewName><Wrong>Front</Wrong></ViewName>"), False, False),
        ("invalid enum hidden behind decisive error", wrap(vid + name + "<ViewType>Wrong</ViewType>"), False, False),
        ("malformed XML", f"<{tag}>{vid}{name}", None, False),
        ("wrong response root", wrap(vid + name, "VideoDisplayService.SetVideoViewResponse"), False, False),
        ("valid different operation", wrap(vid, "VideoDisplayService.SetVideoViewRequest"), True, False),
        ("root attribute", f'<{tag} unknown="1">{vid}{name}</{tag}>', False, False),
        ("mixed direct text", wrap(vid + "unexpected" + name), False, False),
    ]
    failures = 0
    for label, xml, expected_valid, expected_advisory in cases:
        got = assess(xml)
        if got == (expected_valid, expected_advisory):
            print(f"OK  VDS-002 disproof {label} (xsd={got[0]}, test_oracle={got[1]})")
        else:
            failures += 1
            print(f"ERR VDS-002 disproof {label}: expected {(expected_valid, expected_advisory)}, got {got}")
    print(f"VDS-002 disproof: {len(cases)-failures}/{len(cases)} PASS")
    return failures



def vds003_disproof() -> int:
    """Test-only diagnostic oracle for exact VDS V2.0 request compositor."""
    schema = compile_schema("IBIS-IP_VideoDisplayService_V2.0.xsd")
    tag = "VideoDisplayService.SetVideoViewRequest"

    def ident(value: str, error: str = "") -> str:
        return f"<ViewID><Value>{value}</Value>{error}</ViewID>"

    def timeout(value: str, error: str = "") -> str:
        return f"<Timeout><Value>{value}</Value>{error}</Timeout>"

    def wrap(content: str, root: str = tag) -> str:
        return f"<{root}>{content}</{root}>"

    def assess(xml: str) -> tuple[bool | None, bool]:
        try:
            doc = etree.fromstring(xml.encode("utf-8"))
        except etree.XMLSyntaxError:
            return None, False
        valid = bool(schema.validate(doc))
        errors = list(schema.error_log)
        if valid or doc.tag != tag or doc.attrib or (doc.text or "").strip():
            return valid, False
        children = list(doc)
        if [c.tag for c in children] != ["ViewID", "Timeout"]:
            return valid, False
        if any((c.tail or "").strip() for c in children):
            return valid, False
        if len(errors) != 1 or errors[0].type_name != "SCHEMAV_ELEMENT_CONTENT" or errors[0].path != f"/{tag}/Timeout":
            return valid, False
        for child in children:
            projected = etree.Element(tag)
            projected.append(etree.fromstring(etree.tostring(child, with_tail=False)))
            if not schema.validate(projected):
                return valid, False
        return valid, True

    vid = ident("1")
    dur = timeout("PT5S")
    ec = "<ErrorCode>DataEstimated</ErrorCode>"
    bad_ec = "<ErrorCode>NotAnErrorCode</ErrorCode>"
    # Lexical and datatype boundary controls do not assert valid device IDs,
    # operational timeout ranges or application behaviour.
    pairs = [("1", "PT5S"), ("0", "PT0S"), ("2147483647", "PT0.5S"),
             ("-2147483648", "-PT1S"), ("2", "P1D")]
    cases = [
        *[(f"single ViewID {i}", wrap(ident(i)), True, False) for i in ("1", "0", "2147483647", "-2147483648")],
        *[(f"single Timeout {d}", wrap(timeout(d)), True, False) for d in ("PT5S", "PT0S", "PT0.5S", "-PT1S", "P1D")],
        ("single ViewID with ErrorCode", wrap(ident("1", ec)), True, False),
        ("single Timeout with ErrorCode", wrap(timeout("PT5S", ec)), True, False),
        *[(f"ordered valid pair {i}/{d}", wrap(ident(i) + timeout(d)), False, True) for i, d in pairs],
        ("pair with both valid ErrorCodes", wrap(ident("1", ec) + timeout("PT5S", ec)), False, True),
        ("reversed pair", wrap(dur + vid), False, False),
        ("duplicate ViewID", wrap(vid + vid), False, False),
        ("duplicate Timeout", wrap(dur + dur), False, False),
        ("extra duplicate Timeout", wrap(vid + dur + dur), False, False),
        ("extra unknown element", wrap(vid + dur + "<Other/>"), False, False),
        ("unknown member instead of Timeout", wrap(vid + "<Other/>"), False, False),
        ("empty request", wrap(""), False, False),
        ("bad integer lexical", wrap(ident("abc") + dur), False, False),
        ("integer overflow", wrap(ident("2147483648") + dur), False, False),
        ("integer underflow", wrap(ident("-2147483649") + dur), False, False),
        ("plain seconds hidden by choice", wrap(vid + timeout("5")), False, False),
        ("invalid duration hidden by choice", wrap(vid + timeout("PT")), False, False),
        ("missing Timeout Value", wrap(vid + "<Timeout/>"), False, False),
        ("wrong Timeout wrapper", wrap(vid + "<Timeout><Wrong>PT5S</Wrong></Timeout>"), False, False),
        ("missing ViewID Value", wrap("<ViewID/>" + dur), False, False),
        ("invalid ViewID ErrorCode", wrap(ident("1", bad_ec) + dur), False, False),
        ("invalid Timeout ErrorCode hidden by choice", wrap(vid + timeout("PT5S", bad_ec)), False, False),
        ("duplicate nested Value", wrap(vid + "<Timeout><Value>PT5S</Value><Value>PT6S</Value></Timeout>"), False, False),
        ("malformed XML", f"<{tag}>{vid}{dur}", None, False),
        ("wrong response root", wrap(vid + dur, "VideoDisplayService.SetVideoViewResponse"), False, False),
        ("valid different operation", wrap(vid, "VideoDisplayService.ListViewCapabilitiesResponse"), True, False),
        ("root attribute", f'<{tag} unknown="1">{vid}{dur}</{tag}>', False, False),
        ("mixed direct text", wrap(vid + "unexpected" + dur), False, False),
    ]
    failures = 0
    for label, xml, expected_valid, expected_advisory in cases:
        got = assess(xml)
        if got == (expected_valid, expected_advisory):
            print(f"OK  VDS-003 disproof {label} (xsd={got[0]}, test_oracle={got[1]})")
        else:
            failures += 1
            print(f"ERR VDS-003 disproof {label}: expected {(expected_valid, expected_advisory)}, got {got}")
    print(f"VDS-003 disproof: {len(cases)-failures}/{len(cases)} PASS")
    return failures



def vds004_disproof() -> int:
    """Test-only diagnostic oracle for exact VDS V2.0 response compositors."""
    schema = compile_schema("IBIS-IP_VideoDisplayService_V2.0.xsd")
    roots = ("VideoDisplayService.SetVideoViewResponse",
             "VideoDisplayService.SetNextViewIndexResponse",
             "VideoDisplayService.GetDisplayStateResponse")
    states = ("On", "Off", "InvalidViewID", "InvalidOperation", "NetworkError", "NoSync")
    ec = "<ErrorCode>DataEstimated</ErrorCode>"
    bad_ec = "<ErrorCode>NotAnErrorCode</ErrorCode>"

    def state_member(value: str) -> str:
        return f"<State>{value}</State>"

    def ident(value: str, error: str = "") -> str:
        return f"<CurrentViewID><Value>{value}</Value>{error}</CurrentViewID>"

    def msg(value: str, error: str = "") -> str:
        return f"<OperationErrorMessage><Value>{value}</Value>{error}</OperationErrorMessage>"

    def wrap(root: str, content: str) -> str:
        return f"<{root}>{content}</{root}>"

    def assess(xml: str) -> tuple[bool | None, bool]:
        try:
            doc = etree.fromstring(xml.encode("utf-8"))
        except etree.XMLSyntaxError:
            return None, False
        valid = bool(schema.validate(doc))
        errors = list(schema.error_log)
        if valid or doc.tag not in roots or doc.attrib or (doc.text or "").strip():
            return valid, False
        children = list(doc)
        names = [c.tag for c in children]
        allowed = (["State", "OperationErrorMessage"],) if doc.tag == roots[1] else (
            ["State", "CurrentViewID"], ["State", "CurrentViewID", "OperationErrorMessage"])
        if names not in allowed or any((c.tail or "").strip() for c in children):
            return valid, False
        if len(errors) != 1 or errors[0].type_name != "SCHEMAV_ELEMENT_CONTENT" or errors[0].path != f"/{doc.tag}/{names[1]}":
            return valid, False
        for child in children:
            projected = etree.Element(doc.tag)
            projected.append(etree.fromstring(etree.tostring(child, with_tail=False)))
            if not schema.validate(projected):
                return valid, False
        return valid, True

    cases = []
    for root in roots:
        st, cid, message = state_member("On"), ident("1"), msg("example")
        second = message if root == roots[1] else cid
        def add(label, content, valid, advisory):
            cases.append((root + " " + label, wrap(root, content), valid, advisory))
        add("empty response element", "", True, False)
        for value in states:
            add("single State " + value, state_member(value), True, False)
            add("ordered pair " + value, state_member(value) + second, False, True)
        add("single error message", message, True, False)
        add("single empty string Value", msg(""), True, False)
        add("single message valid ErrorCode", msg("example", ec), True, False)
        add("single invalid State", state_member("Wrong"), False, False)
        add("single message missing Value", "<OperationErrorMessage/>", False, False)
        add("single message bad ErrorCode", msg("example", bad_ec), False, False)
        add("reversed pair", second + st, False, False)
        add("duplicate State", st + st, False, False)
        add("duplicate second", st + second + second, False, False)
        add("unknown field", st + second + "<Other/>", False, False)
        add("invalid State", state_member("Wrong") + second, False, False)
        add("mixed text", st + "unexpected" + second, False, False)
        if root == roots[1]:
            add("pair with valid ErrorCode", st + msg("example", ec), False, True)
            add("pair with hidden bad ErrorCode", st + msg("example", bad_ec), False, False)
            add("pair with hidden missing Value", st + "<OperationErrorMessage/>", False, False)
            add("CurrentViewID not a member", st + cid, False, False)
        else:
            for n in ("0", "2147483647", "-2147483648"):
                add("single CurrentViewID " + n, ident(n), True, False)
                add("pair CurrentViewID " + n, st + ident(n), False, True)
            add("single CurrentViewID valid ErrorCode", ident("1", ec), True, False)
            add("pair valid ErrorCode", st + ident("1", ec), False, True)
            add("triple", st + cid + message, False, True)
            add("triple with valid ErrorCodes", st + ident("1", ec) + msg("example", ec), False, True)
            add("triple with hidden bad ErrorCode", st + cid + msg("example", bad_ec), False, False)
            add("triple with hidden missing Value", st + cid + "<OperationErrorMessage/>", False, False)
            add("hidden int lexical failure", st + ident("abc"), False, False)
            add("hidden int overflow", st + ident("2147483648"), False, False)
            add("hidden int underflow", st + ident("-2147483649"), False, False)
            add("hidden invalid wrapper", st + "<CurrentViewID/>", False, False)
            add("hidden invalid ErrorCode", st + ident("1", bad_ec), False, False)
            add("ordinary ID plus message outside narrow advisory", cid + message, False, False)
            add("State plus message without ID outside narrow advisory", st + message, False, False)
        cases.append((root + " malformed XML", f"<{root}>{st}", None, False))
        cases.append((root + " root attribute", f'<{root} unknown="1">{st}{second}</{root}>', False, False))
    cases.append(("wrong root", wrap("VideoDisplayService.SetVideoViewRequest", state_member("On") + ident("1")), False, False))
    cases.append(("valid different operation", wrap("VideoDisplayService.SetVideoViewRequest", "<ViewID><Value>1</Value></ViewID>"), True, False))
    failures = 0
    for label, xml, expected_valid, expected_advisory in cases:
        got = assess(xml)
        if got == (expected_valid, expected_advisory):
            print(f"OK  VDS-004 disproof {label} (xsd={got[0]}, test_oracle={got[1]})")
        else:
            failures += 1
            print(f"ERR VDS-004 disproof {label}: expected {(expected_valid, expected_advisory)}, got {got}")
    print(f"VDS-004 disproof: {len(cases)-failures}/{len(cases)} PASS")
    return failures



def vls002_disproof() -> int:
    """Test-only conservative nested choice oracle, never an SDK matcher."""
    from itertools import combinations

    schema = compile_schema("IBIS-IP_VideoLiveService_V2.0.xsd")
    tag = "VideoLiveService.ListAllLiveStreamsResponse"
    record = "ListAllLiveStreamsData"

    def field(name: str, value: str, error: str = "") -> str:
        return f"<{name}><Value>{value}</Value>{error}</{name}>"

    samples = {
        "StreamID": field("StreamID", "1"),
        "CameraName": field("CameraName", "Front camera"),
        "CameraType": field("CameraType", "Interior"),
        "CameraCurrentState": "<CameraCurrentState>Connected</CameraCurrentState>",
        "rtspURI": field("rtspURI", "rtsp://192.0.2.10/live"),
        "VideoWidth": field("VideoWidth", "1920"),
        "VideoHeight": field("VideoHeight", "1080"),
        "VideoCodec": "<VideoCodec>H264</VideoCodec>",
        "FramesPerSecond": field("FramesPerSecond", "25"),
        "Bitrate": field("Bitrate", "4000000"),
        "Mirrored": field("Mirrored", "false"),
        "Flipped": field("Flipped", "false"),
        "Rotation": field("Rotation", "0"),
        "Quality": field("Quality", "100"),
    }
    names = list(samples)
    ordinary = [n for n in names if n not in ("CameraCurrentState", "VideoCodec")]
    ident, camera = samples["StreamID"], samples["CameraName"]
    pair = ident + camera
    message = field("OperationErrorMessage", "example")
    ec = "<ErrorCode>DataEstimated</ErrorCode>"
    bad_ec = "<ErrorCode>NotAnErrorCode</ErrorCode>"

    def wrap(inner: str) -> str:
        return f"<{tag}>{inner}</{tag}>"

    def stream(inner: str) -> str:
        return f"<{record}>{inner}</{record}>"

    def assess(xml: str) -> tuple[bool | None, bool]:
        try:
            doc = etree.fromstring(xml.encode("utf-8"))
        except etree.XMLSyntaxError:
            return None, False
        valid = bool(schema.validate(doc))
        errors = list(schema.error_log)
        if valid or doc.tag != tag or doc.attrib or (doc.text or "").strip():
            return valid, False
        children = list(doc)
        if len(children) != 1 or children[0].tag != record:
            return valid, False
        rec = children[0]
        if rec.attrib or (rec.text or "").strip() or (rec.tail or "").strip():
            return valid, False
        members = list(rec)
        member_names = [c.tag for c in members]
        if member_names[:2] != ["StreamID", "CameraName"]:
            return valid, False
        if member_names != [n for n in names if n in member_names]:
            return valid, False
        if any((c.tail or "").strip() for c in members):
            return valid, False
        if len(errors) != 1 or errors[0].type_name != "SCHEMAV_ELEMENT_CONTENT" or errors[0].path != f"/{tag}/{record}/CameraName":
            return valid, False
        for member in members:
            projected = etree.Element(tag)
            etree.SubElement(projected, record).append(etree.fromstring(etree.tostring(member, with_tail=False)))
            if not schema.validate(projected):
                return valid, False
        return valid, True

    # Partial records isolate the structural contradiction, not PDF validity.
    cases = []
    def add(label, inner, valid, advisory=False):
        cases.append((label, wrap(stream(inner)), valid, advisory))

    for name in names:
        add("single " + name, samples[name], True)
    for name, vals in (("CameraCurrentState", ("NoSync", "NoETHConnection")),
                       ("VideoCodec", ("MJPEG", "MPEG4", "H265", "unknown"))):
        for v in vals:
            add("single enum " + v, f"<{name}>{v}</{name}>", True)
    # All 91 distinct ordered pairs fail; only the ordinary prefix pair is
    # inside this deliberately narrow test-oracle lane.
    for a, b in combinations(names, 2):
        add(a + "+" + b, samples[a] + samples[b], False, (a, b) == ("StreamID", "CameraName"))
    add("ordinary 12-field record", "".join(samples[n] for n in ordinary), False, True)
    add("all 14 fields", "".join(samples.values()), False, True)
    add("prefix and URI", pair + samples["rtspURI"], False, True)
    add("prefix valid ErrorCode", ident + field("CameraName", "Front", ec), False, True)
    add("reversed prefix", camera + ident, False)
    add("duplicate field", pair + camera, False)
    add("unknown field", pair + "<Other/>", False)
    add("empty stream", "", False)
    add("first field invalid", field("StreamID", "abc") + camera, False)
    add("hidden integer overflow", pair + field("VideoWidth", "2147483648"), False)
    add("hidden boolean", pair + field("Mirrored", "yes"), False)
    add("hidden bad state", pair + "<CameraCurrentState>Wrong</CameraCurrentState>", False)
    add("hidden bad codec", pair + "<VideoCodec>Wrong</VideoCodec>", False)
    add("hidden bad ErrorCode", ident + field("CameraName", "Front", bad_ec), False)
    add("hidden missing Value", ident + "<CameraName/>", False)
    add("hidden wrong wrapper", ident + "<CameraName><Wrong>Front</Wrong></CameraName>", False)
    add("hidden duplicate Value", ident + "<CameraName><Value>A</Value><Value>B</Value></CameraName>", False)
    add("mixed record text", ident + "unexpected" + camera, False)
    cases.extend([
        ("empty response", wrap(""), False, False),
        ("two single-field records", wrap(stream(ident) + stream(camera)), True, False),
        ("error-only response", wrap(message), True, False),
        ("two errors", wrap(message + message), True, False),
        ("outer mixed record/error", wrap(stream(ident) + message), False, False),
        ("inner and outer errors", wrap(stream(pair) + message), False, False),
        ("two records one invalid", wrap(stream(pair) + stream(ident)), False, False),
        ("record attribute", wrap(f'<{record} unexpected="1">{pair}</{record}>'), False, False),
        ("root attribute", f'<{tag} unexpected="1">{stream(pair)}</{tag}>', False, False),
        ("wrong root", "<Other>" + stream(pair) + "</Other>", False, False),
        ("malformed XML", f"<{tag}>" + stream(pair), None, False),
    ])
    failures = 0
    for label, xml, expected_valid, expected_advisory in cases:
        got = assess(xml)
        if got == (expected_valid, expected_advisory):
            print(f"OK  VLS-002 disproof {label} (xsd={got[0]}, test_oracle={got[1]})")
        else:
            failures += 1
            print(f"ERR VLS-002 disproof {label}: expected {(expected_valid, expected_advisory)}, got {got}")
    print(f"VLS-002 disproof: {len(cases)-failures}/{len(cases)} PASS")
    return failures


def main() -> int:
    failures = 0

    pools = [
        (
            "VideoLiveService V2.0 official",
            "IBIS-IP_VideoLiveService_V2.0.xsd",
            live_cases(),
        ),
        (
            "VideoRecordingService V2.0 official",
            "IBIS-IP_VideoRecordingService_V2.0.xsd",
            recording_v20_cases() + recording_response_matrix(False) + recording_pause_type_controls(False),
        ),
        (
            "VideoDisplayService V2.0 official",
            "IBIS-IP_VideoDisplayService_V2.0.xsd",
            display_cases(),
        ),
        (
            "VideoRecordingService V2.4 candidate explanatory control",
            "IBIS-IP_VideoRecordingService_V2.4.xsd",
            recording_v24_control_cases() + recording_response_matrix(True) + recording_pause_type_controls(True),
        ),
    ]

    for label, filename, cases in pools:
        print(f"\n{label}")
        try:
            schema = compile_schema(filename)
            print(f"OK  compiled {filename}")
        except Exception as exc:  # noqa: BLE001 - evidence tool
            print(f"ERR compile {filename}: {exc}")
            failures += 1
            continue

        for case in cases:
            if not check(schema, case):
                failures += 1

    failures += vls002_disproof()
    failures += vds002_disproof()
    failures += vds003_disproof()
    failures += vds004_disproof()

    if failures:
        print(f"\nFAILED: {failures} EV-103 check(s) did not match expectation")
        return 1

    print("\nPASSED: EV-103 video compositor behaviour confirmed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
