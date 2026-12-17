#!/usr/bin/env python3
"""Candidate ARA and separately selected DMS XML boundary evidence.

All fixtures are in-memory XML documents with deliberately non-operational
telegram text. No networking, device invocation, routing or provider verdict.
PDF domain limits are distinct from the selected XSD's lexical constraints.
"""
from pathlib import Path
import hashlib
from itertools import product
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
A = "IBIS-IP_AnalogRadioService_V2.4.xsd"
C23 = "IBIS-IP_common_V2.3.xsd"
E22 = "IBIS-IP_Enumerations_V2.2.xsd"
D23 = "IBIS-IP_DeviceManagementService_V2.3.xsd"
D24 = "IBIS-IP_DeviceManagementService_V2.4.xsd"
C24 = "IBIS-IP_common_V2.4.xsd"
E24 = "IBIS-IP_Enumerations_V2.4.xsd"
BLOBS = {
    A: "48fb303b80936d2d762f0889ce0c359e04c16e5b",
    C23: "0d8926c4063c12de9a5e68b6f0addaab35a55dc1",
    E22: "2a23b512379b18e8f122ac1272cef8229fb86283",
    D23: "5fe444cf6d10462cc23fd159eb963abbec42248f",
    D24: "d222dfd98b2be3777576388da7ace8f333d24c3f",
    C24: "1946fd37e29ced605654f49ea3d98cd2fbbdc8e4",
    E24: "2afed8cf23afa91db92b0f043cc5b4ad428b0f25",
}
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
WIRE = "AnalogRadioService.SendTelegram"
T = "AnalogRadioService.RadioTelegramStructure"
UINT_MAX = "4294967295"
SENTINEL = "OFFLINE-NON-TELEGRAM-FIXTURE"

def require(ok, label):
    if not ok:
        raise ValueError(label)

def parse(filename):
    return etree.parse(str(ROOT / filename),
                       etree.XMLParser(resolve_entities=False, no_network=True))

def git_blob(filename):
    raw = (ROOT / filename).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def members(seq):
    return [(e.get("name"), e.get("type"), e.get("minOccurs", "1"),
             e.get("maxOccurs", "1")) for e in seq.findall("xs:element", NS)]

def verify_boundaries():
    for name, digest in BLOBS.items():
        require(git_blob(name) == digest, "exact Git blob: " + name)
    expected_routes = {A:[C23], C23:[E22], E22:[],
                       D23:[C23,E22], D24:[C24,E24], C24:[E24], E24:[]}
    for name, route in expected_routes.items():
        includes = [x.get("schemaLocation") for x in parse(name).findall("xs:include", NS)]
        require(includes == route, "exact dependency route: " + name)
    a = parse(A)
    pairs = [(x.get("name"), x.get("type")) for x in a.findall("xs:element", NS)]
    local = [(x.get("name"), x.get("type")) for x in a.findall("xs:group/xs:sequence/xs:element", NS)]
    require(pairs == local == [(WIRE, T)], "exact service-local root inventory")
    expected = [
        ("RawTelegram", "IBIS-IP.string", "1", "1"),
        ("AnalogChannel", "IBIS-IP.unsignedInt", "1", "1"),
        ("Bitrate", "BitrateEnumeration", "1", "1"),
        ("Repeats", "IBIS-IP.unsignedInt", "0", "1"),
        ("MaxRepeatInterval", "IBIS-IP.unsignedInt", "0", "1"),
        ("Transmitter", "TransmitterStructure", "0", "1"),
    ]
    for typ, rows in [(T, expected), ("TransmitterStructure", [
            ("LeadTime", "IBIS-IP.unsignedInt", "0", "1"),
            ("HoldTime", "IBIS-IP.unsignedInt", "0", "1")])]:
        node = a.find(f"xs:complexType[@name='{typ}']", NS)
        seq = node.find("xs:sequence", NS)
        require(len(node) == 1 and members(seq) == rows
                and seq.get("minOccurs","1") == seq.get("maxOccurs","1") == "1",
                "exact sequence " + typ)
    enum = a.findall("xs:simpleType[@name='BitrateEnumeration']/xs:restriction/xs:enumeration", NS)
    require([x.get("value") for x in enum] == ["1200","2400"], "exact bitrate")
    common = parse(C23)
    for name, primitive in [("string","xs:string"), ("unsignedInt","xs:unsignedInt")]:
        seq = common.find(f"xs:complexType[@name='IBIS-IP.{name}']/xs:sequence", NS)
        require(members(seq) == [("Value",primitive,"1","1"),
                                 ("ErrorCode","ErrorCodeEnumeration","0","1")],
                "exact wrapper " + name)
    for filename, has_ara in [(E22,False),(E24,True)]:
        vals = parse(filename).findall(
            "xs:simpleType[@name='ServiceNameEnumeration']/xs:restriction/xs:enumeration", NS)
        names = [e.get("value") for e in vals]
        require(("AnalogRadioService" in names) == has_ara and
                "DeviceManagementService" in names, "service name route: " + filename)
    for filename in (C23,C24):
        seq = parse(filename).find("xs:complexType[@name='ServiceSpecificationStructure']/xs:sequence", NS)
        require(members(seq) == [("ServiceName","ServiceNameEnumeration","1","1"),
                                 ("IBIS-IP-Version","IBIS-IP.NMTOKEN","1","1")],
                "service identification type " + filename)
    print("PASSED: ARA exact selected closure and separate DMS routes")

def wrap(name, value, error=None):
    e = etree.Element(name)
    etree.SubElement(e, "Value").text = value
    if error is not None:
        etree.SubElement(e, "ErrorCode").text = error
    return etree.tostring(e, encoding="unicode")

def test_ara_xml():
    schema = etree.XMLSchema(parse(A))
    outcomes = []
    def check(label, body, valid, root=WIRE):
        doc = etree.fromstring(f"<{root}>{body}</{root}>".encode(),
                              etree.XMLParser(resolve_entities=False,no_network=True))
        require(schema.validate(doc) == valid, "ARA XML mismatch: " + label)
        outcomes.append(valid)
        print("OK ARA offline", label, "valid" if valid else "invalid")
    raw = wrap("RawTelegram", SENTINEL)
    ch = wrap("AnalogChannel","0")
    rate = "<Bitrate>1200</Bitrate>"
    required = raw + ch + rate
    opts = [wrap("Repeats","0"),wrap("MaxRepeatInterval","0"),"<Transmitter/>"]
    for mask in product((False,True),repeat=3):
        check("optional member subset " + "".join(str(int(x)) for x in mask),
              required + "".join(x for x,enabled in zip(opts,mask) if enabled),True)
    for field,values in [
        ("AnalogChannel",[("31",True),("32",True),(UINT_MAX,True),("-1",False),
                          ("4294967296",False),("1.5",False),("invalid",False)]),
        ("Repeats",[("3",True),("4",True),(UINT_MAX,True),("-1",False),
                    ("4294967296",False),("1.5",False),("invalid",False)])]:
        for value,valid in values:
            body = (raw + wrap(field,value) + rate if field == "AnalogChannel"
                    else required + wrap(field,value))
            check(field+" boundary "+value,body,valid)
    # Generic unsignedInt time fields have lexical bounds, not a radio timing policy.
    for field in ("MaxRepeatInterval","LeadTime","HoldTime"):
        for value,valid in [(UINT_MAX,True),("-1",False),("4294967296",False)]:
            frag = wrap(field,value)
            body = required + (frag if field == "MaxRepeatInterval" else
                               "<Transmitter>"+frag+"</Transmitter>")
            check(field+" unsigned boundary "+value,body,valid)
    check("both transmitter members",required+"<Transmitter>"+wrap("LeadTime","0")+
          wrap("HoldTime","0")+"</Transmitter>",True)
    check("second bitrate",raw+ch+"<Bitrate>2400</Bitrate>",True)
    check("unlisted bitrate",raw+ch+"<Bitrate>0</Bitrate>",False)
    check("wrapped direct bitrate",raw+ch+wrap("Bitrate","1200"),False)
    check("empty string schema-only",wrap("RawTelegram","")+ch+rate,True)
    check("raw wrapper with error code",wrap("RawTelegram",SENTINEL,"DataNotValid")+ch+rate,True)
    check("unsigned wrapper with error code",raw+wrap("AnalogChannel","0","OperationNotSupported")+rate,True)
    for i,part in enumerate((raw,ch,rate)):
        parts = [raw,ch,rate]
        check("missing required member "+str(i),"".join(parts[:i]+parts[i+1:]),False)
        check("duplicate required member "+str(i),"".join(parts[:i]+[part,part]+parts[i+1:]),False)
    for i,opt in enumerate(opts):
        check("duplicate optional member "+str(i),required+opt+opt,False)
    check("required sequence order",ch+raw+rate,False)
    check("optional sequence order",required+opts[1]+opts[0],False)
    check("transmitter sequence order",required+"<Transmitter>"+wrap("HoldTime","0")+
          wrap("LeadTime","0")+"</Transmitter>",False)
    check("wrong historical field alias",required+"<TransmitterType/>",False)
    check("unknown field",required+"<Unknown/>",False)
    check("unwrapped raw","<RawTelegram>OFFLINE</RawTelegram>"+ch+rate,False)
    check("unwrapped unsigned",raw+"<AnalogChannel>0</AnalogChannel>"+rate,False)
    check("missing value",raw+"<AnalogChannel><ErrorCode>DataNotValid</ErrorCode></AnalogChannel>"+rate,False)
    check("duplicate value",raw+"<AnalogChannel><Value>0</Value><Value>0</Value></AnalogChannel>"+rate,False)
    check("reversed wrapper",raw+"<AnalogChannel><ErrorCode>DataNotValid</ErrorCode><Value>0</Value></AnalogChannel>"+rate,False)
    check("unknown error code",raw+wrap("AnalogChannel","0","Unknown")+rate,False)
    for root in ("AnalogRadioService.SendFFSKTelegram","AnalogRadioService.SendTelegramRequest",
                 "AnalogRadioService.SendTelegramResponse","AnalogRadioService.DataAcceptedResponse",
                 "AnalogRadioService.RadioTelegramStructure"):
        check("absent service root "+root,"",False,root)
    require(len(outcomes)==63 and sum(outcomes)==22,"exact ARA fixture inventory")
    return sum(outcomes),len(outcomes)-sum(outcomes)

def test_dms_route_xml():
    """Only existing DMS response roots; never substitute their closures into ARA."""
    outcomes = []
    for filename,has_ara in [(D23,False),(D24,True)]:
        schema = etree.XMLSchema(parse(filename))
        for suffix in ("GetServiceInformation","GetServiceStatus"):
            root = "DeviceManagementService."+suffix+"Response"
            inner = root+"Data"
            for name,version,expected in [
                ("DeviceManagementService","2.3",True),
                ("AnalogRadioService","2.4",has_ara),
                ("AnalogRadioService","2.3",has_ara),
                ("UnknownService","2.4",False)]:
                spec = "<ServiceName>"+name+"</ServiceName>"+wrap("IBIS-IP-Version",version)
                if suffix == "GetServiceInformation":
                    body = ("<ServiceInformationList><ServiceInformation><Service>"+spec+
                            "</Service>"+wrap("Autostart","false")+
                            "</ServiceInformation></ServiceInformationList>")
                else:
                    body = ("<ServiceSpecificationWithStateList><ServiceSpecificationWithState>"
                            "<ServiceSpecification>"+spec+"</ServiceSpecification>"
                            "<ServiceState>running</ServiceState></ServiceSpecificationWithState>"
                            "</ServiceSpecificationWithStateList>")
                doc = etree.fromstring(("<"+root+"><"+inner+">"+
                    wrap("TimeStamp","2000-01-01T00:00:00Z")+body+"</"+inner+"></"+root+">").encode(),
                    etree.XMLParser(resolve_entities=False,no_network=True))
                label = filename+" "+suffix+" "+name+" "+version
                require(schema.validate(doc) == expected,"DMS route XML mismatch: "+label)
                outcomes.append(expected)
                print("OK DMS separate offline route",label,"valid" if expected else "invalid")
    require(len(outcomes)==16 and sum(outcomes)==8,"exact separate DMS fixture inventory")
    return sum(outcomes),len(outcomes)-sum(outcomes)

if __name__ == "__main__":
    verify_boundaries()
    av,ai=test_ara_xml()
    dv,di=test_dms_route_xml()
    print(f"PASSED: ARA V2.4 offline boundaries {av} valid/{ai} invalid; separate DMS routes {dv} valid/{di} invalid; zero probes")
