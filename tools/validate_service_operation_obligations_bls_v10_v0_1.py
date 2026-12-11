#!/usr/bin/env python3
"""Beacon V1.0 reviewed module, exact stored XSDs, offline only."""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
BLS10 = "sdk_manifest/service_operation_obligations_bls_v10_v0.1.json"
BLS10_SCHEMA = "sdk_manifest/service_operation_obligations_bls_v10_v0.1.schema.json"
BLS10_VALIDATOR = "tools/validate_service_operation_obligations_bls_v10_v0_1.py"
S = "BeaconLocationService"
PID = "xsd:BeaconLocationService@1.0:official"
SX, CX, EX = "IBIS-IP_BeaconLocationService_V1.0.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
BLOBS = {"IBIS-IP_BeaconLocationService_V1.0.xsd":"791e2889f2baa4779ab66ae9e77038ff1b4be915","IBIS-IP_common_V1.0.xsd":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c","IBIS-IP_Enumerations_V1.0.xsd":"a9bea5bc73003ed91ded8519db06c32c4067831d"}
PINS = {"BLS_V1.0":"1756dd8f373defd15988c222bea566a3841af376d987c0b0369f8701f2bc711d","VDV301-2_V1.0_EN":"e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7","VDV301-2_V1.0_DE":"2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75","COMMON_V1.0":"a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf"}
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
ROLE = "client_request_provider_immediate_response"

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def load(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def blob(path):
    raw = (ROOT/path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()

def members(root, typ, compositor):
    node = root.find(f"xs:complexType[@name='{typ}']/xs:{compositor}", NS)
    require(node is not None, "missing type/compositor "+typ)
    require(node.get("minOccurs","1")=="1" and node.get("maxOccurs","1")=="1", "required compositor "+typ)
    return [dict(name=e.get("name"),type=e.get("type"),min_occurs=e.get("minOccurs","1"),max_occurs=e.get("maxOccurs","1")) for e in node.findall("xs:element",NS)]

def member(name, typ, minimum="1", maximum="1"):
    return dict(name=name,type=typ,min_occurs=minimum,max_occurs=maximum)

def verify_bls10(data):
    schema=load(BLS10_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require((p["profile_id"],p["service"],p["xsd_authority"],p["dependency_closure"])==(PID,S,"official",BLOBS),"exact BLS identity")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official route")
    x,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({n.get("schemaLocation") for n in x.findall("xs:include",NS)}=={CX,EX} and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact include closure")
    require({n.get("name") for n in x.findall("xs:complexType",NS)}=={S+".GetDataResponseStructure",S+".DataContent"},"two exact named types")
    require(not x.findall("xs:group",NS),"no BLS service group")
    pairs=[(n.get("name"),n.get("type")) for n in x.findall("xs:element",NS)]
    require(pairs==[(S+".GetDataResponse",S+".GetDataResponseStructure")],"single exact service root")
    require(not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"no inferred generic roots")
    require(p["historical_packaging_review"]["selected_service_global_pairs"]==[list(a) for a in pairs],"actual selected root map")
    payload=[member("TimeStamp","IBIS-IP.dateTime"),member("BeaconCode","IBIS-IP.NMTOKEN"),member("BeaconTime","IBIS-IP.time","0"),member("BeaconDistance","IBIS-IP.double")]
    require(p["beacon_payload_members"]==payload==members(x,S+".DataContent","sequence"),"exact beacon payload order and multiplicity")
    pins={z["source_id"]:z["expected_sha256"] for z in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    require(all(pins.get(k)==v for k,v in PINS.items()),"exact original source pins")
    def check_locators(value):
        if isinstance(value,dict):
            if "source_id" in value and "printed_pages" in value:
                require(value["source_id"] in PINS and value["sha256"]==PINS[value["source_id"]],"exact locator source")
            for z in value.values(): check_locators(z)
        elif isinstance(value,list):
            for z in value: check_locators(z)
    check_locators(p)
    aux=load(p["normative_scope_review"]["auxiliary_review"])
    require(aux["policy"]["guidance_review_complete"] is True and aux["policy"]["audit_ready"] is False and aux["sources"][0]["state"]=="PIN_VERIFIED_SUPPLEMENTARY_GUIDANCE" and aux["sources"][0]["expected_sha256"]=="247b9938b5cacad60aa0ad4a2776d14d238e6da3e6bf56c35b77286150a0c4eb","supplementary source not primary authority")
    enums=[z.get("value") for z in e.findall("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration",NS)]
    require(enums==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"exact error enum, no OperationNotSupported")
    for typ,primitive in (("string","string"),("boolean","boolean"),("int","int")):
        require(members(c,"IBIS-IP."+typ,"sequence")==[member("Value","xs:"+primitive),member("ErrorCode","ErrorCodeEnumeration","0")],"exact wrapper "+typ)
    require([o["operation"] for o in p["operations"]]==["GetData","SubscribeData","UnsubscribeData"],"three exact documented operations")
    require(p["service_presence"]["obligation"]=="UNRESOLVED" and p["service_presence"]["minimum_instances"] is None and p["service_presence"]["maximum_instances"] is None,"no deployment minimum or maximum inferred")
    for i,o in enumerate(p["operations"]):
        verb=("Get","Subscribe","Unsubscribe")[i]
        life=i!=0
        req=verb+"RequestStructure" if life else None
        resp=verb+"ResponseStructure" if life else S+".GetDataResponseStructure"
        expected_resp=[member("Active","IBIS-IP.boolean"),member("OperationErrorMessage","IBIS-IP.string")] if life else [member("Data",S+".DataContent"),member("OperationErrorMessage","IBIS-IP.string")]
        expected_req=[member("Client-IP-Address","IBIS-IP.string"),member("ReplyPort","IBIS-IP.int","0"),member("ReplyPath","IBIS-IP.string","0")] if life else []
        require(o["interaction_role"]==ROLE and o["data_family"]=="Data" and o["operation_kind"]==("query","subscribe","unsubscribe")[i],"exact role and family")
        require(o["documented_request_type"]==req and o["documented_response_type"]==resp and o["transport_method"]==("POST" if life else "GET"),"exact HTTP body/type role")
        require(o["request_schema_ref"]==({"filename":CX,"root":None,"type":req,"declaration_scope":"common_type_only"} if life else None),"request type context only")
        require(o["immediate_response_schema_ref"]==({"filename":CX,"root":None,"type":resp,"declaration_scope":"common_type_only"} if life else {"filename":SX,"root":S+".GetDataResponse","type":resp,"declaration_scope":"service_global_element"}),"response type/root context")
        require(o["request_members"]==expected_req and (not life or members(c,req,"sequence")==expected_req),"exact request members")
        require(o["response_members"]==expected_resp==members(c if life else x,resp,"choice"),"exact response choice")
        require(o["xsd_structure"]=={"service_group_members":[],"service_global_elements":[] if life else [S+".GetDataResponse"],"common_types":[req,resp] if life else [],"get_request_default_anytype":False},"no fabricated roots/group")
        require(o["obligation"]=="UNRESOLVED" and o["condition"] is None and o["unsupported_response"] is None and not o["automatic_probe_allowed"],"no unsupported provider verdict or probes")
        require(o["probe_policy"]==("explicit_opt_in_required" if life else "passive_only") and o["invocation_effect"]==("read_only","subscription_create","subscription_remove")[i],"invocation safety")
        require(o["normative_review"]["group_application"]=="conditional_shared_model_only" and o["normative_review"]["independent_baseline"]=="UNRESOLVED" and not o["normative_review"]["condition_false_or_unknown_fault_allowed"],"conditional family only")
        rc=o["response_context"]
        require(rc["compositor"]=="choice" and rc["mandatory_value_in_error_wrapper"] and not rc["operation_not_supported_enum_allowed"] and not rc["universal_unsupported_encoding_established"],"no inferred unsupported encoding")
        cb=o["callback_context"]
        if i==1:
            require(cb["change_notification_documented"] and cb["payload_schema_ref"] is None and cb["http_ack_requirement"]==cb["xml_ack_requirement"]==cb["delivery_interval"]=="UNRESOLVED" and not cb["heartbeat_member_in_immediate_response"],"no later heartbeat or invented callback ACK")
        else: require(cb is None,"no other callback")
        require(o["inventory_locator"]["printed_pages"]==[7] and o["historical_inventory_locator"]["printed_pages"]==[52],"actual inventory locators")
    historical=p["historical_packaging_review"]
    require(historical["original_service_blob"]=="2a653ba7d35a6e91b5fd691eb5c606160192ab9e" and historical["original_aggregate_blob"]=="41289eaed2674a169fdf77a10a2eff293c76d5c4" and not historical["whole_schema_equivalence_established"] and not historical["aggregate_root_adapter_inferred"] and not historical["common_publication_is_executable_substitute"],"historical packaging boundaries")
    findings=load("audit_registry/finding_semantic_classification_v0.1.json")
    records=next(v for v in findings.values() if isinstance(v,list) and len(v)==192)
    require({"LS-003","SUB-001","CE-025","DRCOM10-002"}<={z["finding_id"] for z in records},"reuse historical identities")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=3,obligations_terminal=0,obligations_unresolved=3,automatic_probes_allowed=0,obligations_reviewed=3),"derived module counts")

def test_bls10_negative_controls(data):
    controls=[
        ("profile version alias",lambda p:p.update(profile_id="xsd:BeaconLocationService@1.1:official")),
        ("authority promotion",lambda p:p.update(xsd_authority="candidate")),
        ("wrong dependency",lambda p:p["dependency_closure"].update({CX:"0"*40})),
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"][1].update(operation="GetData")),
        ("UDP import",lambda p:p["operations"][0].update(transport_method="UDP")),
        ("Get body invented",lambda p:p["operations"][0].update(request_schema_ref=p["operations"][1]["request_schema_ref"])),
        ("subscribe GET",lambda p:p["operations"][1].update(transport_method="GET")),
        ("service group invented",lambda p:p["operations"][0]["xsd_structure"].update(service_group_members=[S+".GetDataResponse"])),
        ("raw UDP root",lambda p:p["operations"][0]["immediate_response_schema_ref"].update(root=S+".Data")),
        ("generic subscribe root",lambda p:p["operations"][1]["request_schema_ref"].update(root="SubscribeRequest")),
        ("TerminateSubscribe alias",lambda p:p["operations"][2]["request_schema_ref"].update(type="TerminateSubscribeRequestStructure")),
        ("hyphenated ReplyPath",lambda p:p["operations"][1]["request_members"][2].update(name="Reply-Path")),
        ("heartbeat import",lambda p:p["operations"][1]["callback_context"].update(heartbeat_member_in_immediate_response=True)),
        ("callback XML ACK",lambda p:p["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("callback HTTP ACK",lambda p:p["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
        ("callback payload alias",lambda p:p["operations"][1]["callback_context"].update(payload_schema_ref={"type":"DataAcceptedResponseStructure"})),
        ("callback interval invented",lambda p:p["operations"][1]["callback_context"].update(delivery_interval="mandatory")),
        ("mandatory Get",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional unsubscribe",lambda p:p["operations"][2].update(obligation="OPTIONAL")),
        ("self-proving condition",lambda p:p["operations"][1].update(condition={"fact":"confirmed_support","equals":True})),
        ("unsupported 404",lambda p:p["operations"][0].update(unsupported_response={"status":404})),
        ("unsupported enum",lambda p:p["operations"][0]["response_context"].update(operation_not_supported_enum_allowed=True)),
        ("automatic query",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("passive subscribe",lambda p:p["operations"][1].update(probe_policy="passive_only")),
        ("passive unsubscribe",lambda p:p["operations"][2].update(probe_policy="passive_only")),
        ("wrong DE pin",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("wrong EN locator",lambda p:p["operations"][0]["historical_inventory_locator"].update(printed_pages=[53])),
        ("mandatory deployment",lambda p:p["service_presence"].update(minimum_instances=1)),
        ("aggregate equivalence",lambda p:p["historical_packaging_review"].update(whole_schema_equivalence_established=True)),
        ("aggregate root adapter",lambda p:p["historical_packaging_review"].update(aggregate_root_adapter_inferred=True)),
        ("later Common substitution",lambda p:p["historical_packaging_review"].update(common_publication_is_executable_substitute=True)),
        ("auxiliary status obligation",lambda p:p["historical_packaging_review"].update(auxiliary_status_is_operation_authority=True)),
        ("BeaconTime required",lambda p:p["beacon_payload_members"][2].update(min_occurs="1")),
        ("BeaconDistance optional",lambda p:p["beacon_payload_members"][3].update(min_occurs="0")),
        ("Data branch mislabeled",lambda p:p["operations"][0]["response_members"][0].update(name="AllData")),
    ]
    require(len(controls)==36,"negative control inventory")
    for name,mutate in controls:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_bls10(trial)
        except (ValueError,ValidationError): print("OK BLS V1.0 negative control rejected:",name)
        else: raise ValueError("BLS V1.0 negative control accepted: "+name)
    print("PASSED: BLS V1.0 3 reviewed unresolved operations; 1 global root; 2 named types; 1 GET/2 POST; 36 rejected controls; no probes")

def test_bls10_instances():
    """Only selected service root; no new generic on-wire roots or live calls."""
    parser=etree.XMLParser(resolve_entities=False,no_network=True)
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX),parser))
    def wrap(inner,root=S+".GetDataResponse"):
        return "<"+root+">"+inner+"</"+root+">"
    stamp="<TimeStamp><Value>2026-01-01T10:00:00Z</Value></TimeStamp>"
    code="<BeaconCode><Value>B1</Value></BeaconCode>"
    time="<BeaconTime><Value>10:00:00Z</Value></BeaconTime>"
    distance="<BeaconDistance><Value>12.5</Value></BeaconDistance>"
    err="<OperationErrorMessage><Value>Unavailable</Value></OperationErrorMessage>"
    body=lambda s:"<Data>"+s+"</Data>"
    cases=[
        ("minimal",wrap(body(stamp+code+distance)),True),
        ("optional time",wrap(body(stamp+code+time+distance)),True),
        ("error branch",wrap(err),True),
        ("missing distance",wrap(body(stamp+code)),False),
        ("missing code",wrap(body(stamp+distance)),False),
        ("missing timestamp",wrap(body(code+distance)),False),
        ("wrong order",wrap(body(stamp+distance+code)),False),
        ("both choice branches",wrap(body(stamp+code+distance)+err),False),
        ("empty choice",wrap(""),False),
        ("error wrapper missing Value",wrap("<OperationErrorMessage><ErrorCode>FaultData</ErrorCode></OperationErrorMessage>"),False),
        ("unknown enum",wrap("<OperationErrorMessage><Value>No support</Value><ErrorCode>OperationNotSupported</ErrorCode></OperationErrorMessage>"),False),
        ("raw root",wrap(stamp+code+distance,S+".Data"),False),
    ]
    for label,xml,expected in cases:
        got=schema.validate(etree.fromstring(xml.encode(),parser))
        require(got==expected,"XML control "+label+" expected "+str(expected)+" actual "+str(got))
        print("OK BLS V1.0 XML control:",label, "PASS" if got else "FAIL as expected")
    print("PASSED: 12 exact selected service-root XML controls")

if __name__=="__main__":
    data=load(BLS10)
    verify_bls10(data)
    test_bls10_negative_controls(data)
    test_bls10_instances()
