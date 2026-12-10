#!/usr/bin/env python3
"""DRCOM20-001 V1.0 exact-authority lower-boundary backcheck; offline fixtures only."""
from pathlib import Path
import tempfile
from lxml import etree

from validate_common_v10_ev117 import COMMON, ENUMS, COMMON_BLOB, ENUMS_BLOB, git_blob_sha, need

XS = "http://www.w3.org/2001/XMLSchema"
ROOTS = {
    "TestInternationalText": "InternationalTextType",
    "TestStringWrapper": "IBIS-IP.string",
    "TestLanguageWrapper": "IBIS-IP.language",
    "TestBeaconPoint": "BeaconPointStructure",
}
DIRECT = "<Value>Hello</Value><Language>de</Language>"
NESTED_VALUE = "<Value><Value>Hello</Value></Value><Language>de</Language>"
NESTED_LANGUAGE = "<Value>Hello</Value><Language><Value>de</Value></Language>"
NESTED_BOTH = "<Value><Value>Hello</Value></Value><Language><Value>de</Value></Language>"
ERROR = "<ErrorCode>DataEstimated</ErrorCode>"
BEACON = "<BeaconCode><Value>b1</Value></BeaconCode>"

def instance(root, body):
    return f"<{root}>{body}</{root}>"

def main():
    repo = Path(__file__).resolve().parents[1]
    files = {COMMON: COMMON_BLOB, ENUMS: ENUMS_BLOB}
    with tempfile.TemporaryDirectory(prefix="drcom20_001_v10_") as tmp:
        folder = Path(tmp)
        for name, blob in files.items():
            raw = (repo / name).read_bytes()
            need(git_blob_sha(raw) == blob, f"exact official {name} blob={blob}")
            (folder / name).write_bytes(raw)
        root = etree.parse(str(folder / COMMON))
        ns = {"xs": XS}
        includes = root.xpath("/xs:schema/xs:include/@schemaLocation", namespaces=ns)
        need(includes == [ENUMS], "exact Common V1.0 include route")
        for field, expected in (("Value", "xs:string"), ("Language", "xs:language")):
            types = root.xpath(
                f"/xs:schema/xs:complexType[@name='InternationalTextType']/xs:sequence/xs:element[@name='{field}']/@type",
                namespaces=ns,
            )
            need(types == [expected], f"InternationalTextType.{field} direct {expected}")
        harness = folder / "test_only_harness.xsd"
        harness.write_text(
            f'<xs:schema xmlns:xs="{XS}" elementFormDefault="qualified">'
            f'<xs:include schemaLocation="{COMMON}"/>'
            + "".join(f'<xs:element name="{name}" type="{typ}"/>' for name, typ in ROOTS.items())
            + "</xs:schema>", encoding="utf-8"
        )
        schema = etree.XMLSchema(etree.parse(str(harness)))
        cases = [
            ("direct primitive", "TestInternationalText", DIRECT, True),
            ("direct primitive with optional ErrorCode", "TestInternationalText", DIRECT + ERROR, True),
            ("only Value nested", "TestInternationalText", NESTED_VALUE, False),
            ("only Language nested", "TestInternationalText", NESTED_LANGUAGE, False),
            ("both PDF wrappers nested", "TestInternationalText", NESTED_BOTH, False),
            ("independent actual string wrapper", "TestStringWrapper", "<Value>Hello</Value>", True),
            ("independent actual language wrapper", "TestLanguageWrapper", "<Value>de</Value>", True),
            ("BeaconPoint context direct", "TestBeaconPoint", BEACON + "<Desciption>" + DIRECT + "</Desciption>", True),
            ("BeaconPoint context PDF nested", "TestBeaconPoint", BEACON + "<Desciption>" + NESTED_BOTH + "</Desciption>", False),
        ]
        for label, name, body, expected in cases:
            ok = schema.validate(etree.fromstring(instance(name, body).encode("utf-8")))
            errors = list(schema.error_log)
            need(ok == expected, f"{label}: {'VALID' if ok else 'INVALID'} expected={'VALID' if expected else 'INVALID'}; errors={[(e.type_name, e.path, e.message) for e in errors]}")
            if not expected:
                need(any(e.type_name == "SCHEMAV_CVC_TYPE_3_1_2" for e in errors), f"{label}: simple-type child-content rejection")
        print(f"PASS: DRCOM20-001 V1.0 {len(cases)}/{len(cases)} exact-authority synthetic instance controls")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
