#!/usr/bin/env python3
"""Distance V1.0 reviewed UDP module; no addressed operations, offline only."""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
DLS10 = "sdk_manifest/service_operation_obligations_dls_v10_v0.1.json"
DLS10_SCHEMA = "sdk_manifest/service_operation_obligations_dls_v10_v0.1.schema.json"
DLS10_VALIDATOR = "tools/validate_service_operation_obligations_dls_v10_v0_1.py"
S = "DistanceLocationService"
PID = "xsd:DistanceLocationService@1.0:official"
SX, CX, EX = "IBIS-IP_DistanceLocationService_V1.0.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
BLOBS = {"IBIS-IP_DistanceLocationService_V1.0.xsd":"e6fdc418b6ddaba75d3fbe8f048d1c6d70e023b6","IBIS-IP_common_V1.0.xsd":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c","IBIS-IP_Enumerations_V1.0.xsd":"a9bea5bc73003ed91ded8519db06c32c4067831d"}
PINS = {"DLS_V1.0":"bdcbb3b2188f109944d687e6511209c5f049f25e1770bb3f4df596542d5009c4","VDV301-2_V1.0_EN":"e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7","VDV301-2_V1.0_DE":"2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75","COMMON_V1.0":"a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf"}
NS = {"xs":"http://www.w3.org/2001/XMLSchema"}
ROLE = "provider_unsolicited_datagram_consumer_group_membership"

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

def verify_dls10(data):
    schema=load(DLS10_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require((p["profile_id"],p["service"],p["xsd_authority"],p["dependency_closure"])==(PID,S,"official",BLOBS),"exact DLS identity")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official route")
    x,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({n.get("schemaLocation") for n in x.findall("xs:include",NS)}=={CX,EX} and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact include closure")
    require([n.get("name") for n in x.findall("xs:complexType",NS)]==[S+".DataStructure"],"single named type")
    require(not x.findall("xs:group",NS),"no DLS group")
    pairs=[(n.get("name"),n.get("type")) for n in x.findall("xs:element",NS)]
    require(pairs==[(S+".Data",S+".DataStructure")],"single exact service root")
    require(not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"no inferred generic roots")
    u=p["udp_datagram"]
    require(u["payload_schema_ref"]=={"filename":SX,"root":S+".Data","type":S+".DataStructure","declaration_scope":"service_global_element"},"direct selected datagram")
    payload=[member("Distance","IBIS-IP.double"),member("Odometer-Pulses","IBIS-IP.int","0")]
    require(u["payload_members"]==payload==members(x,S+".DataStructure","sequence"),"exact payload sequence and multiplicity")
    require(u["payload_compositor"]=="sequence" and not x.findall("xs:complexType/xs:choice",NS),"not HTTP response Choice")
    for typ in ("double","int"):
        expected=[member("Value","xs:"+typ),member("ErrorCode","ErrorCodeEnumeration","0")]
        require(u["wrapper_members"][typ]==expected==members(c,"IBIS-IP."+typ,"sequence"),"exact wrapper "+typ)
    enums=[z.get("value") for z in e.findall("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration",NS)]
    require(enums==u["error_codes"]==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"exact error enum")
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
    inv=p["operation_inventory_review"]
    require(p["operations"]==[] and p["inventory_state"]=="inventory_verified" and inv["state"]=="DOCUMENTED_NO_ADDRESSED_OPERATIONS" and inv["subscription_family_applicability"]=="NOT_APPLICABLE_DOCUMENTED_UDP" and inv["authority_gap"] is False,"documented absence, not missing inventory")
    require(not inv["http_operations_applicable"] and inv["subscription_groups"]==inv["excluded_structural_families"]==inv["unpaired_gets"]==[],"no artificial HTTP groups")
    require(u["transport"]=="UDP" and u["delivery"]=="cyclic_multicast" and u["interaction_role"]==ROLE,"UDP interaction distinct")
    require(u["request_schema_ref"] is u["immediate_response_schema_ref"] is u["callback_schema_ref"] is None,"no fabricated addressed endpoints")
    require(u["provider_behavior"]["applicability"]=="UNRESOLVED" and u["provider_behavior"]["publishes_cyclically_to_multicast"] and u["consumer_behavior"]["joins_announced_multicast_group"] and not u["consumer_behavior"]["join_is_ibis_ip_subscription"],"conditional UDP role")
    require(u["cadence"]["avoid_below_seconds"]==1 and u["cadence"]["rule_kind"]=="avoidance_guidance_not_fixed_interval" and u["cadence"]["fixed_period_seconds"] is None and u["cadence"]["maximum_silence_seconds"] is None and not u["cadence"]["packet_loss_verdict_allowed"],"no invented timer verdict")
    d=u["discovery"]
    require(d["protocol_label"]=="_ibisip_udp" and d["minimum_service_specific_srv_fields"]==["service_name","protocol"] and d["required_txt_keys"]==["ver","multicast"] and "Port" in d["general_srv_fields"],"exact discovery split")
    require(d["port_allocation"] is None and not d["missing_port_permitted_inferred"] and not d["example_address_is_fixed"] and not d["http_path_routing_inferred"],"no port/address or path inference")
    require(u["application_ack_requirement"]==u["heartbeat_requirement"]=="NOT_ESTABLISHED" and not u["automatic_probe_allowed"] and not u["live_network_join_authorized"] and not u["provider_verdict_allowed"],"offline only")
    require(p["service_presence"]["obligation"]=="UNRESOLVED" and p["service_presence"]["minimum_instances"] is p["service_presence"]["maximum_instances"] is None,"no universal deployment duty")
    h=p["historical_packaging_review"]
    require(h["original_service_global_pairs"]==h["selected_service_global_pairs"]==[list(a) for a in pairs] and not h["whole_schema_equivalence_established"] and not h["historical_aggregate_recompiled"] and not h["common_publication_is_executable_substitute"],"historical scope only")
    findings=load("audit_registry/finding_semantic_classification_v0.1.json")
    records=next(v for v in findings.values() if isinstance(v,list) and len(v)==192)
    require({"LS-002","LS-003"}<={z["finding_id"] for z in records},"reuse historical identities")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=0,obligations_terminal=0,obligations_unresolved=0,automatic_probes_allowed=0,obligations_reviewed=0),"zero addressed operations, one verified profile")

def test_dls10_negative_controls(data):
    controls=[
        ("wrong profile",lambda p:p.update(profile_id="xsd:DistanceLocationService@2.0:official")),
        ("wrong authority",lambda p:p.update(xsd_authority="candidate")),
        ("wrong dependency",lambda p:p["dependency_closure"].update({CX:"0"*40})),
        ("invented Get",lambda p:p["operations"].append({"operation":"GetData"})),
        ("invented Subscribe",lambda p:p["operations"].append({"operation":"SubscribeData"})),
        ("inventory missing",lambda p:p.update(inventory_state="unverified")),
        ("authority gap",lambda p:p["operation_inventory_review"].update(authority_gap=True)),
        ("HTTP applies",lambda p:p["operation_inventory_review"].update(http_operations_applicable=True)),
        ("invented triplet",lambda p:p["operation_inventory_review"]["subscription_groups"].append("Data")),
        ("excluded structural triplet",lambda p:p["operation_inventory_review"]["excluded_structural_families"].append("Data")),
        ("unpaired Get",lambda p:p["operation_inventory_review"]["unpaired_gets"].append("GetData")),
        ("HTTP role",lambda p:p["udp_datagram"].update(interaction_role="client_request_provider_immediate_response")),
        ("HTTP transport",lambda p:p["udp_datagram"].update(transport="HTTP")),
        ("wrong root",lambda p:p["udp_datagram"]["payload_schema_ref"].update(root=S+".GetDataResponse")),
        ("response choice",lambda p:p["udp_datagram"].update(payload_compositor="choice")),
        ("optional Distance",lambda p:p["udp_datagram"]["payload_members"][0].update(min_occurs="0")),
        ("mandatory pulses",lambda p:p["udp_datagram"]["payload_members"][1].update(min_occurs="1")),
        ("normalized alias",lambda p:p["udp_datagram"]["payload_members"][1].update(name="OdometerPulses")),
        ("error-only wrapper",lambda p:p["udp_datagram"]["wrapper_members"]["double"][0].update(min_occurs="0")),
        ("wrong enum",lambda p:p["udp_datagram"]["error_codes"].append("OperationNotSupported")),
        ("required error code",lambda p:p["udp_datagram"]["wrapper_members"]["int"][1].update(min_occurs="1")),
        ("invented request",lambda p:p["udp_datagram"].update(request_schema_ref={"type":"GetDataRequest"})),
        ("invented callback",lambda p:p["udp_datagram"].update(callback_schema_ref={"root":S+".Data"})),
        ("invented ACK",lambda p:p["udp_datagram"].update(application_ack_requirement="MANDATORY")),
        ("invented heartbeat",lambda p:p["udp_datagram"].update(heartbeat_requirement="MANDATORY")),
        ("join is Subscribe",lambda p:p["udp_datagram"]["consumer_behavior"].update(join_is_ibis_ip_subscription=True)),
        ("fixed cadence",lambda p:p["udp_datagram"]["cadence"].update(fixed_period_seconds=1)),
        ("invented silence threshold",lambda p:p["udp_datagram"]["cadence"].update(maximum_silence_seconds=3)),
        ("packet loss verdict",lambda p:p["udp_datagram"]["cadence"].update(packet_loss_verdict_allowed=True)),
        ("wrong protocol label",lambda p:p["udp_datagram"]["discovery"].update(protocol_label="_ibisip_http")),
        ("missing multicast TXT",lambda p:p["udp_datagram"]["discovery"].update(required_txt_keys=["ver"])),
        ("example address fixed",lambda p:p["udp_datagram"]["discovery"].update(example_address_is_fixed=True)),
        ("invented port",lambda p:p["udp_datagram"]["discovery"].update(port_allocation=1234)),
        ("missing SRV port permission",lambda p:p["udp_datagram"]["discovery"].update(missing_port_permitted_inferred=True)),
        ("automatic probe",lambda p:p["udp_datagram"].update(automatic_probe_allowed=True)),
        ("live join",lambda p:p["udp_datagram"].update(live_network_join_authorized=True)),
        ("manufacturer fault",lambda p:p["udp_datagram"].update(provider_verdict_allowed=True)),
        ("mandatory deployment",lambda p:p["service_presence"].update(minimum_instances=1)),
        ("wrong pin",lambda p:p["operation_inventory_review"]["evidence"][0].update(sha256="0"*64)),
        ("whole historical equivalence",lambda p:p["historical_packaging_review"].update(whole_schema_equivalence_established=True)),
    ]
    require(len(controls)==40,"negative control inventory")
    for name,mutate in controls:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_dls10(trial)
        except (ValueError,ValidationError): print("OK DLS V1.0 negative control rejected:",name)
        else: raise ValueError("DLS V1.0 negative control accepted: "+name)
    print("PASSED: DLS V1.0 0 addressed operations; 1 UDP data structure; 40 rejected controls; no probes")

def test_dls10_instances():
    """Selected XSD syntax only; no transport, semantic numeric or provider verdict."""
    parser=etree.XMLParser(resolve_entities=False,no_network=True)
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX),parser))
    def wrap(inner,root=S+".Data"):
        return "<"+root+">"+inner+"</"+root+">"
    def distance(v="12.5",err=""):
        return "<Distance><Value>"+v+"</Value>"+err+"</Distance>"
    def pulses(v="42",err="",tag="Odometer-Pulses"):
        return "<"+tag+"><Value>"+v+"</Value>"+err+"</"+tag+">"
    d,p=distance(),pulses()
    cases=[
        ("minimal",wrap(d),True),
        ("optional pulses",wrap(d+p),True),
        ("both wrapper error codes",wrap(distance(err="<ErrorCode>DataEstimated</ErrorCode>")+pulses(err="<ErrorCode>FaultData</ErrorCode>")),True),
        ("negative lexical values only",wrap(distance("-1.5")+pulses("-1")),True),
        ("minimum xs:int",wrap(d+pulses("-2147483648")),True),
        ("maximum xs:int",wrap(d+pulses("2147483647")),True),
        ("missing Distance",wrap(p),False),
        ("wrong order",wrap(p+d),False),
        ("duplicate Distance",wrap(d+d),False),
        ("duplicate pulses",wrap(d+p+p),False),
        ("missing Distance Value",wrap("<Distance><ErrorCode>FaultData</ErrorCode></Distance>"),False),
        ("missing pulse Value",wrap(d+"<Odometer-Pulses><ErrorCode>FaultData</ErrorCode></Odometer-Pulses>"),False),
        ("fractional pulse",wrap(d+pulses("1.5")),False),
        ("int overflow",wrap(d+pulses("2147483648")),False),
        ("int underflow",wrap(d+pulses("-2147483649")),False),
        ("invalid double",wrap(distance("not-a-number")),False),
        ("unknown enum",wrap(distance(err="<ErrorCode>OperationNotSupported</ErrorCode>")),False),
        ("normalized pulse alias",wrap(d+pulses(tag="OdometerPulses")),False),
        ("HTTP response root",wrap(d,S+".GetDataResponse"),False),
        ("invented timestamp",wrap("<TimeStamp><Value>2026-01-01T10:00:00Z</Value></TimeStamp>"+d),False),
        ("HTTP error envelope",wrap("<OperationErrorMessage><Value>Unavailable</Value></OperationErrorMessage>"),False),
    ]
    require(len(cases)==21 and sum(expected for _,_,expected in cases)==6,"exact XML coverage")
    for label,xml,expected in cases:
        got=schema.validate(etree.fromstring(xml.encode(),parser))
        require(got==expected,"XML control "+label+" expected "+str(expected)+" actual "+str(got))
        print("OK DLS V1.0 XML control:",label, "PASS" if got else "FAIL as expected")
    print("PASSED: 21 exact selected datagram-root XML controls (6 valid / 15 invalid)")

if __name__=="__main__":
    data=load(DLS10)
    verify_dls10(data)
    test_dls10_negative_controls(data)
    test_dls10_instances()
