#!/usr/bin/env python3
"""JIS V1.0 candidate A: offline exact selected XSD controls; no production aliases."""
import hashlib
from pathlib import Path
from lxml import etree

XS = {"xs": "http://www.w3.org/2001/XMLSchema"}
ROOT = "JourneyInformationService.ListAllViaPointResponse"
TYPE = ROOT + "Structure"
CANON = "AllViaPointData"
PDF = "AllViapointInformationData"
CANON_TYPE = "JourneyInformationService.AllViaPointData"
PDF_TYPE = "JourneyInformationService.AllViaPoinData"
JIS = "IBIS-IP_JourneyInformationService_V1.0.xsd"
COMMON = "IBIS-IP_common_V1.0.xsd"
ENUM = "IBIS-IP_Enumerations_V1.0.xsd"
BLOBS = {
    JIS: "8c303db5a9c0548d66b90174d9c329d33092ad24",
    COMMON: "194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c",
    ENUM: "a9bea5bc73003ed91ded8519db06c32c4067831d",
}
STAMP = "<TimeStamp><Value>2026-12-10T00:00:00Z</Value></TimeStamp>"
VIA = "<ViaPoint><ViaPointRef><Value>vp1</Value></ViaPointRef></ViaPoint>"
ERR = "<OperationErrorMessage><Value>test error</Value></OperationErrorMessage>"

def need(condition, detail):
    if not condition:
        raise AssertionError(detail)

def wrap(name, body, attrs=""):
    return f"<{name}{attrs}>{body}</{name}>"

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
    need(query(choice + f"[@name='{CANON}']/@type") == [CANON_TYPE], "exact choice type")
    need(not query(f"/xs:schema/xs:complexType[@name='{PDF_TYPE}']"), "PDF misspelled type absent")
    schema = etree.XMLSchema(doc)
    payload = STAMP + VIA
    cases = [
        ("canonical success", wrap(ROOT, wrap(CANON, payload)), True, None),
        ("canonical repeated ViaPoint", wrap(ROOT, wrap(CANON, payload + VIA)), True, None),
        ("operation error choice", wrap(ROOT, ERR), True, None),
        ("canonical explicit xsi:type", wrap(ROOT, wrap(CANON, payload, ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="' + CANON_TYPE + '"')), True, None),
        ("literal PDF element only", wrap(ROOT, wrap(PDF, payload)), False, "SCHEMAV_ELEMENT_CONTENT"),
        ("PDF spelling case-normalized only", wrap(ROOT, wrap("AllViaPointInformationData", payload)), False, "SCHEMAV_ELEMENT_CONTENT"),
        ("literal PDF xsi:type only", wrap(ROOT, wrap(CANON, payload, ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:type="' + PDF_TYPE + '"')), False, "SCHEMAV_CVC_ELT_4_2"),
        ("missing mandatory ViaPoint", wrap(ROOT, wrap(CANON, STAMP)), False, "SCHEMAV_ELEMENT_CONTENT"),
        ("success and error mutually exclusive", wrap(ROOT, wrap(CANON, payload) + ERR), False, "SCHEMAV_ELEMENT_CONTENT"),
    ]
    for label, xml, expected, error in cases:
        valid = schema.validate(etree.fromstring(xml.encode()))
        errors = [(e.type_name, e.path, e.message) for e in schema.error_log]
        need(valid == expected, f"{label} validity={valid}, expected={expected}; {errors}")
        if error:
            need(any(e[0] == error for e in errors), f"{label}: expected {error}; {errors}")
        print(f"OK {label}: {'VALID' if valid else 'INVALID'}; {errors}")
    print(f"PASS JIS V1.0 candidate A: {len(cases)}/{len(cases)} exact-authority controls (4 valid, 5 invalid)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
