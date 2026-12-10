#!/usr/bin/env python3
"""JIS V1.0 candidate E: specific-block type reference and GetAllData contrast."""
from pathlib import Path
from lxml import etree
from validate_jis_v10_candidate_a import BLOBS, JIS, COMMON, ENUM, XS, STAMP, ERR, need, wrap
import hashlib

BLOCK = "JourneyInformationService.RetrieveSpecificBlockInformationResponse"
GET = "JourneyInformationService.GetAllDataResponse"
CASES = ((BLOCK, "SpecificBlockInformationData", "AllData"),
         (GET, "AllData", "SpecificBlockInformationData"))
CORRECT_TYPE = "JourneyInformationService.DataContent"
PDF_TYPE = "JourneyInformationService.Data"

def point(index):
    return wrap("Point", wrap("PointIndex", wrap("Value", str(index)))
                + wrap("PointType", "<BeaconPoint><BeaconCode><Value>b1</Value></BeaconCode></BeaconPoint>")
                + wrap("DistanceToPreviousPoint", wrap("Value", "0")))

TRIP = wrap("TripSequence", "<TripRef><Value>t1</Value></TripRef>"
            + wrap("PointSequence", point(1) + point(2)))

def typed(name):
    return ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="' + name + '"'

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
    for root, element, other in CASES:
        typ = root + "Structure"
        need(query(f"/xs:schema/xs:element[@name='{root}']/@type") == [typ], "distinct actual response type: " + root)
        choice = f"/xs:schema/xs:complexType[@name='{typ}']/xs:choice/xs:element"
        need(query(choice + "/@name") == [element, "OperationErrorMessage"], "exact choice names " + root)
        need(query(choice + f"[@name='{element}']/@type") == [CORRECT_TYPE], "shared payload type " + root)
    need(not query(f"/xs:schema/xs:complexType[@name='{PDF_TYPE}']"), "PDF type absent in JIS")
    schema = etree.XMLSchema(doc)
    total = valid_count = 0
    for root, element, other in CASES:
        payload = STAMP + TRIP
        cases = [
            ("canonical without xsi:type", wrap(root, wrap(element, payload)), True, None, None),
            ("canonical explicit xsi:type", wrap(root, wrap(element, payload, typed(CORRECT_TYPE))), True, None, None),
            ("canonical repeated TripSequence", wrap(root, wrap(element, payload + TRIP)), True, None, None),
            ("operation error choice", wrap(root, ERR), True, None, None),
            ("literal EN T58 xsi:type only" if root == BLOCK else "GetAllData contrast wrong xsi:type (not affected source)", wrap(root, wrap(element, payload, typed(PDF_TYPE))), False, "SCHEMAV_CVC_ELT_4_2", "/" + root + "/" + element),
            ("wrong other operation choice name", wrap(root, wrap(other, payload)), False, "SCHEMAV_ELEMENT_CONTENT", "/" + root + "/" + other),
            ("missing mandatory TripSequence", wrap(root, wrap(element, STAMP)), False, "SCHEMAV_ELEMENT_CONTENT", "/" + root + "/" + element),
        ]
        for label, xml, expected, error, path in cases:
            valid = schema.validate(etree.fromstring(xml.encode()))
            errors = [(e.type_name, e.path, e.message) for e in schema.error_log]
            need(valid == expected, f"{root} {label}: validity={valid}, expected={expected}; {errors}")
            if error:
                need(any(e[0] == error and e[1] == path for e in errors), f"{root} {label}: expected {error} at {path}; {errors}")
            print(f"OK {root} {label}: {'VALID' if valid else 'INVALID'}; {errors}")
            total += 1
            valid_count += int(valid)
    need(total == 14 and valid_count == 8, "expected case count")
    print(f"PASS JIS V1.0 candidate E: {total}/{total} exact-authority controls (8 valid, 6 invalid)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
