#!/usr/bin/env python3
"""JIS V1.0 candidate B: actual response root, exact selected schema, offline only."""
from pathlib import Path
from lxml import etree
from validate_jis_v10_candidate_a import BLOBS, JIS, COMMON, ENUM, XS, STAMP, ERR, need, wrap
import hashlib

ROOT = "JourneyInformationService.ListAllAdditionalDisplayInformationResponse"
TYPE = ROOT + "Structure"
CANON = "AllAdditionalDisplayInformation"
PDF = "AllAdditionalDisplayInformationData"
DATA_TYPE = "JourneyInformationService.AllAdditionalDisplayInformationData"
ITEM = "<AdditionalDisplayInformation><Value>Test</Value><Language>de</Language></AdditionalDisplayInformation>"
NESTED = "<AdditionalDisplayInformation><Value><Value>Test</Value></Value><Language><Value>de</Value></Language></AdditionalDisplayInformation>"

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
    need(query(f"/xs:schema/xs:element[@name='{ROOT}']/@type") == [TYPE], "exact global root/type")
    choice = f"/xs:schema/xs:complexType[@name='{TYPE}']/xs:choice/xs:element"
    need(query(choice + "/@name") == [CANON, "OperationErrorMessage"], "exact choice names")
    need(query(choice + f"[@name='{CANON}']/@type") == [DATA_TYPE], "PDF type name itself correct")
    common = etree.parse(str(repo / COMMON))
    for field, typ in (("Value", "xs:string"), ("Language", "xs:language")):
        need(common.xpath(f"/xs:schema/xs:complexType[@name='InternationalTextType']/xs:sequence/xs:element[@name='{field}']/@type", namespaces=XS) == [typ], "direct Common primitive " + field)
    schema = etree.XMLSchema(doc)
    payload = STAMP + ITEM
    cases = [
        ("canonical success", wrap(ROOT, wrap(CANON, payload)), True, None, None),
        ("canonical repeated AdditionalDisplayInformation", wrap(ROOT, wrap(CANON, payload + ITEM)), True, None, None),
        ("operation error choice", wrap(ROOT, ERR), True, None, None),
        ("correct explicit xsi:type", wrap(ROOT, wrap(CANON, payload, ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="' + DATA_TYPE + '"')), True, None, None),
        ("literal PDF element only", wrap(ROOT, wrap(PDF, payload)), False, "SCHEMAV_ELEMENT_CONTENT", "/" + ROOT + "/" + PDF),
        ("missing mandatory AdditionalDisplayInformation", wrap(ROOT, wrap(CANON, STAMP)), False, "SCHEMAV_ELEMENT_CONTENT", "/" + ROOT + "/" + CANON),
        ("success and error mutually exclusive", wrap(ROOT, wrap(CANON, payload) + ERR), False, "SCHEMAV_ELEMENT_CONTENT", "/" + ROOT + "/OperationErrorMessage"),
        ("separate DRCOM20-001 nested wrapper negative control", wrap(ROOT, wrap(CANON, STAMP + NESTED)), False, "SCHEMAV_CVC_TYPE_3_1_2", "/" + ROOT + "/" + CANON + "/AdditionalDisplayInformation/Value"),
    ]
    for label, xml, expected, error, path in cases:
        valid = schema.validate(etree.fromstring(xml.encode()))
        errors = [(e.type_name, e.path, e.message) for e in schema.error_log]
        need(valid == expected, f"{label} validity={valid}, expected={expected}; {errors}")
        if error:
            need(any(e[0] == error and e[1] == path for e in errors), f"{label}: expected {error} at {path}; {errors}")
        print(f"OK {label}: {'VALID' if valid else 'INVALID'}; {errors}")
    print(f"PASS JIS V1.0 candidate B: {len(cases)}/{len(cases)} exact-authority controls (4 valid, 4 invalid)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
