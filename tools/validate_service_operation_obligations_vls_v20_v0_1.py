#!/usr/bin/env python3
"""Independent VLS V2.0 inventory and offline synthetic XML audit controls.

The pinned XSD is the only XML authority. No URI resolution, device access,
provider verdict, split-record repair or runtime matcher is performed here.
"""
from pathlib import Path
import copy
import hashlib
import json
from lxml import etree
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "sdk_manifest/service_operation_obligations_vls_v20_v0.1.json"
SCHEMA = ROOT / "sdk_manifest/service_operation_obligations_vls_v20_v0.1.schema.json"
S = "VideoLiveService"
SX = "IBIS-IP_VideoLiveService_V2.0.xsd"
C = "IBIS-IP_common_V2.0.xsd"
E = "IBIS-IP_Enumerations_V2.0.xsd"
R = S + ".ListAllLiveStreamsResponse"
T = R + "Structure"
BLOBS = {SX:"d8c52f5de9ef3f5915524fef12da11eabf0ca041",
         C:"8608e3dcd665c197c34da7f6ec6af5a3758da164",
         E:"27e3c183b00381d959622d13c10543123af8eef6"}
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
INNER = [
    ("StreamID","IBIS-IP.int"), ("CameraName","IBIS-IP.string"),
    ("CameraType","IBIS-IP.string"), ("CameraCurrentState","VideoSourceCurrentStateEnumeration"),
    ("rtspURI","IBIS-IP.anyURI"), ("VideoWidth","IBIS-IP.int"),
    ("VideoHeight","IBIS-IP.int"), ("VideoCodec","VideoCodecEnumeration"),
    ("FramesPerSecond","IBIS-IP.int"), ("Bitrate","IBIS-IP.int"),
    ("Mirrored","IBIS-IP.boolean"), ("Flipped","IBIS-IP.boolean"),
    ("Rotation","IBIS-IP.int"), ("Quality","IBIS-IP.int"),
]
OUTER = [("ListAllLiveStreamsData", S+".LiveStreamData","1","unbounded"),
         ("OperationErrorMessage","IBIS-IP.string","1","unbounded")]
ENUMS = {
    "VideoSourceCurrentStateEnumeration":["Connected","NoSync","NoETHConnection"],
    "VideoCodecEnumeration":["MJPEG","MPEG4","H264","H265","unknown"],
    "ErrorCodeEnumeration":["DataEstimated","FaultData","NoScheduleDataAvailable",
       "DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],
}
WRAPPERS = {"int":"xs:int","string":"xs:string","anyURI":"xs:anyURI","boolean":"xs:boolean"}

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def parsed(path):
    return etree.parse(str(path), etree.XMLParser(resolve_entities=False,no_network=True))

def members(node):
    return [(e.get("name"),e.get("type"),e.get("minOccurs","1"),e.get("maxOccurs","1"))
            for e in node.findall("xs:element",NS)]

def manifest_members(rows):
    return [(e["name"],e["type"],e["min_occurs"],e["max_occurs"]) for e in rows]

def choice(owner, name):
    typ = owner.find(f"xs:complexType[@name='{name}']",NS)
    require(typ is not None, "missing complex type "+name)
    model = typ.find("xs:choice",NS)
    require(model is not None and len(typ)==1 and model.get("minOccurs","1")=="1"
            and model.get("maxOccurs","1")=="1", "exact choice compositor "+name)
    return members(model)

def verify_vls20(data):
    Draft202012Validator(load(SCHEMA)).validate(data)
    p = data["profiles"][0]
    sem = p["vls_semantic_review"]
    require(p["dependency_closure"]==BLOBS,"exact closure")
    for filename,sha in BLOBS.items():
        require(blob(ROOT/filename)==sha,"blob mismatch "+filename)
    service,common,enums=(parsed(ROOT/n).getroot() for n in (SX,C,E))
    pairs=[(R,T)]
    actual=[(e.get("name"),e.get("type")) for e in service.findall("xs:element",NS)]
    local=[(e.get("name"),e.get("type")) for e in service.findall("xs:group/xs:sequence/xs:element",NS)]
    require(actual==local==pairs,"one global and one local group member")
    require(sem["selected_service_global_pairs"]==sem["selected_service_group_pairs"]==[list(x) for x in pairs],"manifest root inventory")
    require(not common.findall("xs:element",NS) and not enums.findall("xs:element",NS),"no dependency globals")
    require([e.get("schemaLocation") for e in service.findall("xs:include",NS)]==[C,E],"service includes")
    require([e.get("schemaLocation") for e in common.findall("xs:include",NS)]==[E] and not enums.findall("xs:include",NS),"transitive includes")
    expected_inner=[(n,t,"1","1") for n,t in INNER]
    for name,expected in [(T,OUTER),(S+".LiveStreamData",expected_inner)]:
        require(choice(service,name)==expected and manifest_members(sem["service_choices"][name])==expected,"exact choice "+name)
    for name,expected in ENUMS.items():
        owner=enums if name=="ErrorCodeEnumeration" else service
        actual=[e.get("value") for e in owner.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration",NS)]
        require(actual==expected and sem["selected_enumerations"][name]==expected,"exact enum "+name)
    for name,primitive in WRAPPERS.items():
        typ=common.find(f"xs:complexType[@name='IBIS-IP.{name}']/xs:sequence",NS)
        require(typ is not None and members(typ)==[("Value",primitive,"1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")],"exact wrapper "+name)
    require(sem["primitive_wrappers"]==WRAPPERS,"wrapper manifest")
    o=p["operations"][0]
    require(len(p["operations"])==1 and o["operation"]=="ListAllLiveStreams","single operation")
    require(o["transport_method"]=="GET" and o["operation_kind"]=="query" and o["invocation_effect"]=="read_only" and o["request_schema_ref"] is None and not o["request_members"],"bodyless read-only List")
    require(o["obligation"]=="UNRESOLVED" and o["condition"] is None and not o["automatic_probe_allowed"],"no invented duty/probe")
    require(o["normative_review"]["group_application"]=="not_subscription_family_member" and not any(sem[x] for x in ("documented_families","parameterized_families","unpaired_get_operations")),"no family")
    require(o["callback_context"] is None and not sem["uri_fetch_allowed"] and not sem["uri_credentials_logging_allowed"] and not sem["media_availability_inferred"],"no external access or callback")
    require(manifest_members(o["response_members"])==OUTER,"outer response inventory")
    pins={e["source_id"]:e["expected_sha256"] for e in load(ROOT/"audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_locs(value):
        if isinstance(value,dict):
            if {"source_id","sha256","printed_pages"} <= value.keys():
                require(pins.get(value["source_id"])==value["sha256"] and all(n>0 for n in value["printed_pages"]),"source pin")
            for child in value.values():
                check_locs(child)
        elif isinstance(value,list):
            for child in value:
                check_locs(child)
    check_locs(data)
    require((ROOT/p["normative_scope_review"]["source_review"]).is_file(),"tracked report")
    return p

def test_vls20_negative_controls(data):
    """Reject inventory, provenance, duty, compositor and privacy promotions."""
    tests=[
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"].append(p["operations"][0])),
        ("wrong dependency",lambda p:p["dependency_closure"].update({C:"0"*40})),
        ("wrong authority",lambda p:p.update(xsd_authority="candidate")),
        ("wrong source pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("mandatory duty",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional duty",lambda p:p["operations"][0].update(obligation="OPTIONAL")),
        ("probe",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("POST",lambda p:p["operations"][0].update(transport_method="POST")),
        ("request root",lambda p:p["operations"][0].update(request_schema_ref={"root":S+".ListAllLiveStreamsRequest"})),
        ("Get family promotion",lambda p:p["operations"][0]["normative_review"].update(group_application="conditional_shared_model_only")),
        ("invented family",lambda p:p["vls_semantic_review"]["documented_families"].append("LiveStreams")),
        ("invented special family",lambda p:p["vls_semantic_review"]["parameterized_families"].append("LiveStreams")),
        ("unpaired Get",lambda p:p["vls_semantic_review"]["unpaired_get_operations"].append("ListAllLiveStreams")),
        ("invented callback",lambda p:p["operations"][0].update(callback_context={"payload_schema_ref":R})),
        ("outer optional",lambda p:p["vls_semantic_review"]["service_choices"][T][0].update(min_occurs="0")),
        ("inner unbounded",lambda p:p["vls_semantic_review"]["service_choices"][S+".LiveStreamData"][0].update(max_occurs="unbounded")),
        ("inner member removed",lambda p:p["vls_semantic_review"]["service_choices"][S+".LiveStreamData"].pop()),
        ("sequence instead of choice",lambda p:p["operations"][0]["response_context"].update(compositor="sequence")),
        ("empty response",lambda p:p["vls_semantic_review"]["empty_response_roots"].append(R)),
        ("unsupported enum",lambda p:p["vls_semantic_review"]["selected_enumerations"]["ErrorCodeEnumeration"].append("OperationNotSupported")),
        ("unsupported verdict",lambda p:p["operations"][0].update(unsupported_response={"state":"NoSync"})),
        ("four-camera minimum",lambda p:p["vls_semantic_review"].update(universal_four_camera_minimum=True)),
        ("split repair",lambda p:p["vls_semantic_review"].update(split_record_repair_allowed=True)),
        ("URI fetch",lambda p:p["vls_semantic_review"].update(uri_fetch_allowed=True)),
        ("credential logging",lambda p:p["vls_semantic_review"].update(uri_credentials_logging_allowed=True)),
        ("media verdict",lambda p:p["vls_semantic_review"].update(media_availability_inferred=True)),
        ("UDP-only",lambda p:p["vls_semantic_review"].update(udp_only=True)),
        ("runtime ingestion",lambda p:p["vls_semantic_review"].update(supplemental_runtime_consumption=True)),
        ("minimum deployment",lambda p:p["service_presence"].update(minimum_instances=1)),
    ]
    for label,mutate in tests:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try:
            verify_vls20(trial)
        except (ValueError,ValidationError):
            print("OK VLS V2.0 negative control rejected:",label)
        else:
            raise ValueError("unexpected accepted mutation: "+label)
    return len(tests)

def test_vls20_xml():
    """Test both choices, primitive wrappers and absent wire roots offline.

    Labels deliberately omit payloads and XML error-log text. Synthetic URIs
    use reserved .invalid names and are never opened, including on failure.
    """
    schema=etree.XMLSchema(parsed(ROOT/SX))
    outcomes=[]
    def check(body,expected,label,root=R):
        node=etree.fromstring(f"<{root}>{body}</{root}>".encode(),
                              etree.XMLParser(resolve_entities=False,no_network=True))
        require(schema.validate(node)==expected,"unexpected XML validity: "+label)
        outcomes.append(expected)
        print("OK VLS V2.0 XML",label,"valid" if expected else "invalid")
    def record(body):
        return "<ListAllLiveStreamsData>"+body+"</ListAllLiveStreamsData>"
    def wrap(name,value,code=None):
        suffix="" if code is None else f"<ErrorCode>{code}</ErrorCode>"
        return f"<{name}><Value>{value}</Value>{suffix}</{name}>"
    samples={"IBIS-IP.int":"1","IBIS-IP.string":"camera","IBIS-IP.anyURI":"rtsp://camera.invalid/stream","IBIS-IP.boolean":"true"}
    values={n:(wrap(n,samples[t]) if t in samples else f"<{n}>{ENUMS[t][0]}</{n}>") for n,t in INNER}
    err=wrap("OperationErrorMessage","synthetic error")
    for n in values:
        check(record(values[n]),True,"singleton "+n)
    # Include duplicate fields and both orderings, not only distinct PDF-order pairs.
    for a in values:
        for b in values:
            check(record(values[a]+values[b]),False,"inner ordered pair "+a+"/"+b)
    check(record("".join(values.values())),False,"complete PDF-shaped record")
    check(record(""),False,"empty inner record")
    check("",False,"empty outer response")
    check(record("<Unknown/>"),False,"unknown inner field")
    check("<Unknown/>",False,"unknown outer branch")
    check(record(values["StreamID"])+record(values["CameraName"]),True,"two records structural only")
    check("".join(record(v) for v in values.values()),True,"fourteen records structural only")
    check(err,True,"one error")
    check(err+err,True,"two errors")
    check(record(values["StreamID"])+err,False,"mixed records then errors")
    check(err+record(values["StreamID"]),False,"mixed errors then records")
    for field,t in INNER:
        if t in samples:
            check(record(wrap(field,samples[t],"DataNotValid")),True,"optional error code "+field)
            check(record(f"<{field}><ErrorCode>DataNotValid</ErrorCode></{field}>"),False,"missing Value "+field)
            check(record(f"<{field}>{samples[t]}</{field}>"),False,"unwrapped "+field)
        else:
            for v in ENUMS[t]:
                check(record(f"<{field}>{v}</{field}>"),True,"enum "+field+" "+v)
            check(record(f"<{field}>OperationNotSupported</{field}>"),False,"unsupported enum "+field)
            check(record(wrap(field,ENUMS[t][0])),False,"wrapped direct enum "+field)
    for code in ENUMS["ErrorCodeEnumeration"]:
        check(wrap("OperationErrorMessage","synthetic error",code),True,"error enum "+code)
    check(wrap("OperationErrorMessage","synthetic error","OperationNotSupported"),False,"unsupported error code")
    check("<OperationErrorMessage><ErrorCode>DataNotValid</ErrorCode></OperationErrorMessage>",False,"missing error Value")
    check(record(wrap("StreamID","2147483648")),False,"int overflow")
    check(record(wrap("StreamID","1.5")),False,"int decimal")
    check(record(wrap("Mirrored","yes")),False,"boolean lexical")
    check(record(wrap("Mirrored","0")),True,"boolean lexical zero")
    check(record(wrap("StreamID","-2147483648")),True,"int signed minimum")
    # xs:anyURI is not a reachability, authentication or RTSP scheme checker.
    check(record(wrap("rtspURI","")),True,"empty anyURI lexical value")
    check(record(wrap("rtspURI","relative/path")),True,"relative anyURI lexical value")
    check(record(wrap("rtspURI","https://camera.invalid/")),True,"non-RTSP anyURI lexical value")
    check(record("<StreamID><ErrorCode>DataNotValid</ErrorCode><Value>1</Value></StreamID>"),False,"wrapper order")
    check(record("<CameraName><Value>a</Value><Value>b</Value></CameraName>"),False,"duplicate Value")
    for root in (S+".ListAllLiveStreamsRequest",S+".GetLiveStreamsResponse",
                 S+".SubscribeLiveStreamsRequest",S+".SubscribeLiveStreamsResponse",
                 S+".UnsubscribeLiveStreamsRequest",S+".UnsubscribeLiveStreamsResponse",
                 S+".LiveStreamsNotification",S+".StartResponse",S+".StopResponse",
                 S+".DataAcceptedResponse","DataAcceptedResponse","SubscribeRequest","UnsubscribeResponse",
                 "ListAllLiveStreamsData","VideoLiveService.LiveStreamData"):
        check("",False,"absent wire root "+root,root)
    return sum(outcomes),len(outcomes)-sum(outcomes)

if __name__=="__main__":
    data=load(MANIFEST)
    verify_vls20(data)
    negatives=test_vls20_negative_controls(data)
    valid,invalid=test_vls20_xml()
    print(f"PASSED: VLS V2.0 1 reviewed unresolved operation; one global and local group member; no family; {negatives} rejected manifest controls; {valid} valid/{invalid} invalid XML controls; zero probes")
