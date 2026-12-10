#!/usr/bin/env python3
"""JIS V1.0 candidate D: primitive versus complex integer request fields."""
from pathlib import Path
from lxml import etree
from validate_jis_v10_candidate_a import BLOBS, JIS, COMMON, ENUM, XS, need, wrap
import hashlib

ROOT = "JourneyInformationService.RetrievePartialTripSequenceRequest"
TYPE = ROOT + "Structure"
START = "StartingTripIndex"
COUNT = "NumberOfTrips"

def field(name, value, extra=""):
    return wrap(name, wrap("Value", str(value)) + extra)

def main():
    repo = Path(__file__).resolve().parents[1]
    for name, blob in BLOBS.items():
        raw = (repo / name).read_bytes()
        actual = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
        need(actual == blob, f"exact selected blob mismatch: {name} {actual}")
        print(f"OK exact blob {name} {actual}")
    doc = etree.parse(str(repo / JIS))
    def query(xpath):
        return doc.xpath(xpath, namespaces=XS)
    need(query("/xs:schema/xs:include/@schemaLocation") == [COMMON, ENUM], "exact include route")
    need(query(f"/xs:schema/xs:element[@name='{ROOT}']/@type") == [TYPE], "actual global root/type")
    seq = f"/xs:schema/xs:complexType[@name='{TYPE}']/xs:sequence/xs:element"
    need(query(seq + "/@name") == [START, COUNT], "exact request fields")
    need(query(seq + "/@type") == ["IBIS-IP.int", "IBIS-IP.int"], "both actual wrapper types")
    common = etree.parse(str(repo / COMMON))
    base = "/xs:schema/xs:complexType[@name='IBIS-IP.int']/xs:sequence/xs:element"
    need(common.xpath(base + "/@name", namespaces=XS) == ["Value", "ErrorCode"], "wrapper members")
    need(common.xpath(base + "/@type", namespaces=XS) == ["xs:int", "ErrorCodeEnumeration"], "wrapper member types")
    need(common.xpath(base + "[@name='ErrorCode']/@minOccurs", namespaces=XS) == ["0"], "optional ErrorCode")
    schema = etree.XMLSchema(doc)
    a, b = field(START, 1), field(COUNT, 2)
    p = "/" + ROOT
    ec = wrap("ErrorCode", "DataEstimated")
    cases = [
        ("canonical wrapped values", a + b, True, []),
        ("signed and zero values schema-only", field(START, -1) + field(COUNT, 0), True, []),
        ("xs:int lexical range boundaries schema-only", field(START, -2147483648) + field(COUNT, 2147483647), True, []),
        ("optional valid ErrorCode in each wrapper schema-only", field(START, 1, ec) + field(COUNT, 2, ec), True, []),
        ("both literal EN primitive fields", wrap(START, "1") + wrap(COUNT, "2"), False,
         [("SCHEMAV_CVC_COMPLEX_TYPE_2_3", p + "/" + START), ("SCHEMAV_CVC_COMPLEX_TYPE_2_3", p + "/" + COUNT)]),
        ("only StartingTripIndex primitive", wrap(START, "1") + b, False,
         [("SCHEMAV_CVC_COMPLEX_TYPE_2_3", p + "/" + START)]),
        ("only NumberOfTrips primitive", a + wrap(COUNT, "2"), False,
         [("SCHEMAV_CVC_COMPLEX_TYPE_2_3", p + "/" + COUNT)]),
        ("empty StartingTripIndex wrapper", wrap(START, "") + b, False,
         [("SCHEMAV_ELEMENT_CONTENT", p + "/" + START)]),
        ("missing NumberOfTrips", a, False, [("SCHEMAV_ELEMENT_CONTENT", p)]),
        ("xs:int overflow", a + field(COUNT, 2147483648), False,
         [("SCHEMAV_CVC_DATATYPE_VALID_1_2_1", p + "/" + COUNT + "/Value")]),
        ("repeated ErrorCode", field(START, 1, ec + ec) + b, False,
         [("SCHEMAV_ELEMENT_CONTENT", p + "/" + START + "/ErrorCode[2]")]),
        ("reversed request order", b + a, False, [("SCHEMAV_ELEMENT_CONTENT", p + "/" + COUNT)]),
    ]
    for label, payload, expected, targets in cases:
        valid = schema.validate(etree.fromstring(wrap(ROOT, payload).encode()))
        errors = [(e.type_name, e.path, e.message) for e in schema.error_log]
        need(valid == expected, f"{label}: validity={valid}, expected={expected}; {errors}")
        for error, path in targets:
            need(any(e[0] == error and e[1] == path for e in errors), f"{label}: expected {error} at {path}; {errors}")
        print(f"OK {label}: {'VALID' if valid else 'INVALID'}; {errors}")
    print(f"PASS JIS V1.0 candidate D: {len(cases)}/{len(cases)} exact-authority controls (4 valid, 8 invalid)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
