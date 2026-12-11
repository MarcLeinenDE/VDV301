#!/usr/bin/env python3
"""Historical unsignedInt ErrorCode multiplicity candidate; exact schemas, offline fixtures."""
from pathlib import Path
import tempfile
from lxml import etree
from validate_common_v10_ev117 import git_blob_sha, need

XS = "http://www.w3.org/2001/XMLSchema"
NS = {"xs": XS}
# Official historical profiles, followed by explicitly separate candidate.
PROFILES = [
    ("1.0", "1.0", "194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c", "a9bea5bc73003ed91ded8519db06c32c4067831d", "official_release"),
    ("2.0", "2.0", "8608e3dcd665c197c34da7f6ec6af5a3758da164", "27e3c183b00381d959622d13c10543123af8eef6", "official_release"),
    ("2.1", "2.1", "05977c9f86c7c9dd0b48f36a4a4e9be32e94659e", "311464690ad60749ed8d326217787e4b8ed0b718", "official_release"),
    ("2.2", "2.2", "468fee6d177e7185dbcd5d3f90cfb114e29e01ae", "2a23b512379b18e8f122ac1272cef8229fb86283", "official_release"),
    ("2.3", "2.2", "0d8926c4063c12de9a5e68b6f0addaab35a55dc1", "2a23b512379b18e8f122ac1272cef8229fb86283", "official_release"),
    ("2.4", "2.4", "1946fd37e29ced605654f49ea3d98cd2fbbdc8e4", "2afed8cf23afa91db92b0f043cc5b4ad428b0f25", "candidate_integration"),
]
ROOTS = {"TestUnsigned": "IBIS-IP.unsignedInt"}
CONTEXT = {"TestCardApp": "CardApplInformations", "TestCardTicket": "CardTicketData", "TestGlobalStatus": "GlobalCardStatus"}
VALUE = "<Value>1</Value>"
A = "<ErrorCode>DataEstimated</ErrorCode>"
B = "<ErrorCode>FaultData</ErrorCode>"

def wrap(name, body):
    return f"<{name}>{body}</{name}>"

def run_case(schema, version, label, name, body, expected, duplicate=False):
    valid = schema.validate(etree.fromstring(wrap(name, body).encode("utf-8")))
    errors = list(schema.error_log)
    need(valid == expected, f"V{version} {label}: actual={valid} expected={expected}; errors={[(e.type_name, e.path, e.message) for e in errors]}")
    if duplicate:
        need(len(errors) == 1 and errors[0].type_name == "SCHEMAV_ELEMENT_CONTENT" and "ErrorCode" in (errors[0].path or "") and "ErrorCode" in errors[0].message, f"V{version} {label}: second ErrorCode content rejection only")
    if not expected:
        need(bool(errors), f"V{version} {label}: actual validation error")

def main():
    repo = Path(__file__).resolve().parents[1]
    total = valid_count = invalid_count = 0
    for v, ev, common_blob, enum_blob, authority in PROFILES:
        common = f"IBIS-IP_common_V{v}.xsd"
        enums = f"IBIS-IP_Enumerations_V{ev}.xsd"
        with tempfile.TemporaryDirectory(prefix="unsignedint_cardinality_") as tmp:
            folder = Path(tmp)
            for name, blob in [(common, common_blob), (enums, enum_blob)]:
                raw = (repo / name).read_bytes()
                need(git_blob_sha(raw) == blob, f"V{v} {authority} exact {name} {blob}")
                (folder / name).write_bytes(raw)
            doc = etree.parse(str(folder / common))
            need(doc.xpath("/xs:schema/xs:include/@schemaLocation", namespaces=NS) == [enums], f"V{v} exact include closure")
            fields = doc.xpath("/xs:schema/xs:complexType[@name='IBIS-IP.unsignedInt']/xs:sequence/xs:element", namespaces=NS)
            need([(x.get("name"), x.get("type"), x.get("minOccurs", "1"), x.get("maxOccurs", "1")) for x in fields] == [("Value", "xs:unsignedInt", "1", "1"), ("ErrorCode", "ErrorCodeEnumeration", "0", "1")], f"V{v} exact wrapper declaration")
            enum = etree.parse(str(folder / enums))
            lexemes = enum.xpath("/xs:schema/xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration/@value", namespaces=NS)
            need("DataEstimated" in lexemes and "FaultData" in lexemes, f"V{v} two independent valid error lexemes")
            roots = dict(ROOTS)
            if v == "1.0":
                roots.update(CONTEXT)
                for typ, member in [("CardApplInformations", "CardApplInformationLength"), ("CardTicketData", "CardTicketDataLength"), ("GlobalCardStatus", "GlobalCardStausID")]:
                    need(doc.xpath(f"/xs:schema/xs:complexType[@name='{typ}']/xs:sequence/xs:element[@name='{member}']/@type", namespaces=NS) == ["IBIS-IP.unsignedInt"], f"V1.0 real context {typ}.{member}")
            harness = folder / "test_only_harness.xsd"
            harness.write_text(f'<xs:schema xmlns:xs="{XS}" elementFormDefault="qualified"><xs:include schemaLocation="{common}"/>' + "".join(f'<xs:element name="{n}" type="{t}"/>' for n,t in roots.items()) + "</xs:schema>", encoding="utf-8")
            schema = etree.XMLSchema(etree.parse(str(harness)))
            cases = [
                ("zero codes", "TestUnsigned", VALUE, True, False),
                ("one code", "TestUnsigned", VALUE+A, True, False),
                ("two different codes", "TestUnsigned", VALUE+A+B, False, True),
            ]
            if v == "1.0":
                cases.extend([
                    ("upper unsigned limit", "TestUnsigned", "<Value>4294967295</Value>"+B, True, False),
                    ("two identical codes", "TestUnsigned", VALUE+A+A, False, True),
                    ("negative value", "TestUnsigned", "<Value>-1</Value>", False, False),
                    ("overflow value", "TestUnsigned", "<Value>4294967296</Value>", False, False),
                    ("unknown code", "TestUnsigned", VALUE+"<ErrorCode>NotAnEnumValue</ErrorCode>", False, False),
                    ("missing required Value", "TestUnsigned", A, False, False),
                    ("wrong order", "TestUnsigned", A+VALUE, False, False),
                ])
                for label, root, pre, member, post in [
                    ("application length", "TestCardApp", "", "CardApplInformationLength", "<CardApplInformationData><Value>7</Value></CardApplInformationData>"),
                    ("ticket length", "TestCardTicket", "<CardTicketDataID><Value>1</Value></CardTicketDataID>", "CardTicketDataLength", "<CardTicketData><Value>7</Value></CardTicketData>"),
                    ("global status ID", "TestGlobalStatus", "", "GlobalCardStausID", ""),
                ]:
                    cases.extend([(label+" single code", root, pre+wrap(member,VALUE+A)+post, True, False), (label+" duplicate codes", root, pre+wrap(member,VALUE+A+B)+post, False, True)])
            for label, name, body, expected, duplicate in cases:
                run_case(schema, v, label, name, body, expected, duplicate)
                total += 1
                valid_count += int(expected)
                invalid_count += int(not expected)
    need((total, valid_count, invalid_count) == (31,16,15), "expected fixture inventory 31 = 16 valid + 15 invalid")
    print(f"PASS: unsignedInt ErrorCode exact-profile controls {total}/{total}; {valid_count} valid, {invalid_count} invalid; V2.4 candidate only; no live calls")

if __name__ == "__main__":
    main()
