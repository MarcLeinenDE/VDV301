#!/usr/bin/env python3
"""JIS V1.0 candidate C: separate XML element from optional explicit type."""
from pathlib import Path
from lxml import etree
from validate_jis_v10_candidate_a import BLOBS, JIS, COMMON, ENUM, XS, STAMP, ERR, need, wrap
import hashlib

ROOTS = ("JourneyInformationService.ListAllRoutesResponse",
         "JourneyInformationService.RetrieveAllRoutesPerLineResponse")
TYPE = ROOTS[0] + "Structure"
ELEMENT = "AllRouteData"
CORRECT_TYPE = "JourneyInformationService.AllRoutesData"
PDF_TYPE = "JourneyInformationService.AllRouteData"

def stop(index):
    return wrap("StopPoint", wrap("StopIndex", wrap("Value", str(index)))
                + wrap("StopRef", wrap("Value", f"s{index}"))
                + wrap("StopName", "<Value>Stop</Value><Language>de</Language>")
                + wrap("DisplayContent", "<LineInformation><LineRef><Value>l1</Value></LineRef></LineInformation>"
                       "<Destination><DestinationRef><Value>d1</Value></DestinationRef></Destination>"))

ROUTE = wrap("Route", "<TripRef><Value>t1</Value></TripRef>"
             + wrap("StopSequence", stop(1) + stop(2)))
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
    for root in ROOTS:
        need(query(f"/xs:schema/xs:element[@name='{root}']/@type") == [TYPE], "actual shared root type: " + root)
    choice = f"/xs:schema/xs:complexType[@name='{TYPE}']/xs:choice/xs:element"
    need(query(choice + "/@name") == [ELEMENT, "OperationErrorMessage"], "exact choice names")
    need(query(choice + f"[@name='{ELEMENT}']/@type") == [CORRECT_TYPE], "exact type")
    need(not query(f"/xs:schema/xs:complexType[@name='{PDF_TYPE}']"), "PDF type absent")
    schema = etree.XMLSchema(doc)
    total = valid_count = 0
    for root in ROOTS:
        payload = STAMP + ROUTE
        cases = [
            ("canonical without xsi:type", wrap(root, wrap(ELEMENT, payload)), True, None, None),
            ("canonical explicit xsi:type", wrap(root, wrap(ELEMENT, payload, typed(CORRECT_TYPE))), True, None, None),
            ("canonical repeated Route", wrap(root, wrap(ELEMENT, payload + ROUTE)), True, None, None),
            ("operation error choice", wrap(root, ERR), True, None, None),
            ("literal PDF xsi:type only", wrap(root, wrap(ELEMENT, payload, typed(PDF_TYPE))), False, "SCHEMAV_CVC_ELT_4_2", "/" + root + "/" + ELEMENT),
            ("plural type label as invented element", wrap(root, wrap("AllRoutesData", payload)), False, "SCHEMAV_ELEMENT_CONTENT", "/" + root + "/AllRoutesData"),
            ("missing mandatory Route", wrap(root, wrap(ELEMENT, STAMP)), False, "SCHEMAV_ELEMENT_CONTENT", "/" + root + "/" + ELEMENT),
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
    print(f"PASS JIS V1.0 candidate C: {total}/{total} exact-authority controls (8 valid, 6 invalid)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
