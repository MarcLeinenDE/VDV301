#!/usr/bin/env python3
"""NLS V1.0 reviewed UDP module; no addressed operations, offline only."""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
NLS10 = "sdk_manifest/service_operation_obligations_nls_v10_v0.1.json"
NLS10_SCHEMA = "sdk_manifest/service_operation_obligations_nls_v10_v0.1.schema.json"
NLS10_VALIDATOR = "tools/validate_service_operation_obligations_nls_v10_v0_1.py"
S = "NetworkLocationService"
PID = "xsd:NetworkLocationService@1.0:official"
SX, CX, EX = "IBIS-IP_NetworkLocationService_V1.0.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
BLOBS = {"IBIS-IP_NetworkLocationService_V1.0.xsd":"bd1f83df2dfa83f36666a3ab3df4457242b387e9","IBIS-IP_common_V1.0.xsd":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c","IBIS-IP_Enumerations_V1.0.xsd":"a9bea5bc73003ed91ded8519db06c32c4067831d"}
PINS = {"NLS_V1.0":"fa45c9ef69635ab8615e4cf7dbd5c0417f8ea154a817ea1c54a73a141c7f4697","VDV301-2_V1.0_EN":"e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7","VDV301-2_V1.0_DE":"2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75","COMMON_V1.0":"a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf"}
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

def verify_nls10(data):
    schema=load(NLS10_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require((p["profile_id"],p["service"],p["xsd_authority"],p["dependency_closure"])==(PID,S,"official",BLOBS),"exact NLS identity")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official route")
    x,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({n.get("schemaLocation") for n in x.findall("xs:include",NS)}=={CX,EX} and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact include closure")
    require([n.get("name") for n in x.findall("xs:complexType",NS)]==[S+".DataStructure"],"single named type")
    require(not x.findall("xs:group",NS),"no NLS group")
    pairs=[(n.get("name"),n.get("type")) for n in x.findall("xs:element",NS)]
    require(pairs==[(S+".Data",S+".DataStructure")],"single exact service root")
    require(not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"no inferred generic roots")
    u=p["udp_datagram"]
    require(u["payload_schema_ref"]=={"filename":SX,"root":S+".Data","type":S+".DataStructure","declaration_scope":"service_global_element"},"direct selected datagram")
    payload=[member("CurrentTripRef","IBIS-IP.NMTOKEN","1"),member("NextPointRef","IBIS-IP.NMTOKEN","1"),member("DistanceToNextPoint","IBIS-IP.double","1"),member("NextStopPointRef","IBIS-IP.NMTOKEN","1"),member("DistanceToNextStopPoint","IBIS-IP.double","1"),member("RouteDeviation","RouteDeviationEnumeration","0"),member("LocationState","LocationStateEnumeration","0")]
    require(u["payload_members"]==payload==members(x,S+".DataStructure","sequence"),"exact payload sequence and multiplicity")
    require(u["payload_compositor"]=="sequence" and not x.findall("xs:complexType/xs:choice",NS),"not HTTP response Choice")
    require(len(payload)==7 and sum(z["min_occurs"]=="1" for z in payload)==5,"exact seven fields, five required")
    for typ in ("double","NMTOKEN"):
        expected=[member("Value","xs:"+typ),member("ErrorCode","ErrorCodeEnumeration","0")]
        require(u["wrapper_members"][typ]==expected==members(c,"IBIS-IP."+typ,"sequence"),"exact wrapper "+typ)
    enums=[z.get("value") for z in e.findall("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration",NS)]
    require(enums==u["error_codes"]==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"exact error enum")
    expected_enums={"ErrorCodeEnumeration":["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"RouteDeviationEnumeration":["onroute","offroute","unknown"],"LocationStateEnumeration":["AfterStop","AtStop","BeforeStop","BetweenStop"]}
    require(u["enum_values"]==expected_enums and sum(len(a) for a in expected_enums.values())==14,"exact selected enum inventory")
    for typ,values in expected_enums.items():
        actual=[z.get("value") for z in e.findall("xs:simpleType[@name='"+typ+"']/xs:restriction/xs:enumeration",NS)]
        require(actual==values,"exact enum values "+typ)
        review=u["enum_review"][typ]
        require(set(review["documented_values_de"])==set(review["documented_values_en"])==set(values) and not review["normalization_allowed"] and not review["order_is_xml_sequence"],"bilingual enum membership "+typ)
    annotation=x.find("xs:complexType[@name='NetworkLocationService.DataStructure']/xs:sequence/xs:element[@name='NextPointRef']/xs:annotation/xs:documentation",NS)
    require(annotation is not None and annotation.text=="Ref to the CurrentPoint on the CurrentTrip from JourneyInformationService","exact annotation evidence")
    ref=u["reference_context"]
    require(ref["finding_id"]=="LS-004" and ref["author_intent"]=="UNRESOLVED" and not ref["referential_integrity_established"] and not ref["point_index_mapping_established"] and not ref["runtime_diagnostic_allowed"] and not ref["automatic_reference_repair_allowed"],"context only")
    supplement=load("audit_registry/supplemental_findings_v0.1.json")
    ls4=[z for z in supplement["entries"] if z["finding_id"]=="LS-004"]
    require(len(ls4)==1 and ls4[0]["state"]=="context_verified" and ls4[0]["sdk_disposition"]["activation_class"]=="no_runtime_diagnostic" and not ls4[0]["sdk_disposition"]["active_sdk_consumption"],"exact supplemental disposition")
    est=u["estimated_data_context"]
    require(est["continuation_permitted"] and not est["continuation_mandatory_established"] and est["marking_when_estimated_values_transmitted"]=="DataEstimated" and est["marking_condition_requires_independent_evidence"],"conditional estimate example")
    require(est["wrappable_members"]==[z["name"] for z in payload[:5]] and est["direct_enum_members"]==[z["name"] for z in payload[5:]] and not est["all_fields_must_carry_code"] and est["exact_marked_field_set"] is None and not est["error_only_value_allowed"],"no invented marking field set")
    require(est["consumer_may_discard"] and est["consumer_may_forward_with_indication"] and not est["automatic_estimate_detection"] and not est["automatic_semantic_verdict_allowed"] and est["algorithm"] is est["maximum_error"] is est["recovery_deadline_seconds"] is None,"no invented fallback verdict")
    dep=p["functional_information_dependencies"]
    require(dep["journey_information_service"]=="current_route" and dep["physical_location_services"]=="position_information" and dep["specific_jis_operations"]==[] and dep["required_physical_service_set"] is dep["external_service_version"] is None and not dep["xml_schema_dependency"] and not dep["cross_service_availability_verdict_allowed"] and not dep["automatic_probe_allowed"],"functional dependency distinct from XSD and operations")
    require(u["units"]=={"DistanceToNextPoint":"m","DistanceToNextStopPoint":"m","unit_source":"selected_xsd_annotation","pdf_rows_explicit_unit":False},"distance unit attribution")
    require(not u["semantic_boundaries"]["numeric_bounds_established"] and not u["semantic_boundaries"]["negative_distance_semantic_acceptance_established"] and u["semantic_boundaries"]["route_deviation_default"] is u["semantic_boundaries"]["location_state_default"] is None,"no inferred numerical or enum semantics")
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
    require(h["original_service_filename"]==SX and h["original_service_blob"]==BLOBS[SX] and h["original_standalone_byte_identical"] and h["supplemental_findings"]==["LS-004"],"original standalone NLS bytes")
    findings=load("audit_registry/finding_semantic_classification_v0.1.json")
    records=next(v for v in findings.values() if isinstance(v,list) and len(v)==192)
    require({"LS-003"}<={z["finding_id"] for z in records},"reuse historical identities")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=0,obligations_terminal=0,obligations_unresolved=0,automatic_probes_allowed=0,obligations_reviewed=0),"zero addressed operations, one verified profile")

def test_nls10_negative_controls(data):
    controls=[
        ("wrong profile",lambda p:p.update(profile_id="xsd:NetworkLocationService@2.0:official")),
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
        ("optional required trip",lambda p:p["udp_datagram"]["payload_members"][0].update(min_occurs="0")),
        ("optional next point",lambda p:p["udp_datagram"]["payload_members"][1].update(min_occurs="0")),
        ("optional next point distance",lambda p:p["udp_datagram"]["payload_members"][2].update(min_occurs="0")),
        ("optional stop ref",lambda p:p["udp_datagram"]["payload_members"][3].update(min_occurs="0")),
        ("optional stop distance",lambda p:p["udp_datagram"]["payload_members"][4].update(min_occurs="0")),
        ("mandatory route deviation",lambda p:p["udp_datagram"]["payload_members"][5].update(min_occurs="1")),
        ("mandatory location state",lambda p:p["udp_datagram"]["payload_members"][6].update(min_occurs="1")),
        ("annotation alias",lambda p:p["udp_datagram"]["payload_members"][1].update(name="CurrentPointRef")),
        ("reference string",lambda p:p["udp_datagram"]["payload_members"][1].update(type="IBIS-IP.string")),
        ("wrapped direct enum",lambda p:p["udp_datagram"]["payload_members"][5].update(type="IBIS-IP.string")),
        ("route enum alias",lambda p:p["udp_datagram"]["enum_values"]["RouteDeviationEnumeration"].append("OnRoute")),
        ("location enum alias",lambda p:p["udp_datagram"]["enum_values"]["LocationStateEnumeration"].append("Unknown")),
        ("default route",lambda p:p["udp_datagram"]["semantic_boundaries"].update(route_deviation_default="unknown")),
        ("default location",lambda p:p["udp_datagram"]["semantic_boundaries"].update(location_state_default="AtStop")),
        ("mandatory GPS fallback",lambda p:p["udp_datagram"]["estimated_data_context"].update(continuation_mandatory_established=True)),
        ("unconditional estimate marking",lambda p:p["udp_datagram"]["estimated_data_context"].update(marking_condition_requires_independent_evidence=False)),
        ("blanket error marking",lambda p:p["udp_datagram"]["estimated_data_context"].update(all_fields_must_carry_code=True)),
        ("fixed marked field set",lambda p:p["udp_datagram"]["estimated_data_context"].update(exact_marked_field_set=["NextPointRef"])),
        ("enum error wrapper",lambda p:p["udp_datagram"]["estimated_data_context"]["wrappable_members"].append("LocationState")),
        ("mandatory estimate algorithm",lambda p:p["udp_datagram"]["estimated_data_context"].update(algorithm="dead_reckoning")),
        ("invented estimate deadline",lambda p:p["udp_datagram"]["estimated_data_context"].update(recovery_deadline_seconds=5)),
        ("estimated data semantic verdict",lambda p:p["udp_datagram"]["estimated_data_context"].update(automatic_semantic_verdict_allowed=True)),
        ("invented JIS operation duty",lambda p:p["functional_information_dependencies"]["specific_jis_operations"].append("GetAllData")),
        ("invented physical service floor",lambda p:p["functional_information_dependencies"].update(required_physical_service_set=["GNSSLocationService"])),
        ("functional dependency is schema import",lambda p:p["functional_information_dependencies"].update(xml_schema_dependency=True)),
        ("cross service fault verdict",lambda p:p["functional_information_dependencies"].update(cross_service_availability_verdict_allowed=True)),
        ("invented referential check",lambda p:p["udp_datagram"]["reference_context"].update(referential_integrity_established=True)),
        ("automatic reference repair",lambda p:p["udp_datagram"]["reference_context"].update(automatic_reference_repair_allowed=True)),
        ("LS-004 runtime diagnostic",lambda p:p["udp_datagram"]["reference_context"].update(runtime_diagnostic_allowed=True)),
        ("wrong unit",lambda p:p["udp_datagram"]["units"].update(DistanceToNextPoint="km")),
        ("invented numerical bound",lambda p:p["udp_datagram"]["semantic_boundaries"].update(numeric_bounds_established=True)),
        ("negative distance semantic acceptance",lambda p:p["udp_datagram"]["semantic_boundaries"].update(negative_distance_semantic_acceptance_established=True)),
        ("annotation author intent assumed",lambda p:p["udp_datagram"]["reference_context"].update(author_intent="confirmed")),
        ("error-only wrapper",lambda p:p["udp_datagram"]["wrapper_members"]["double"][0].update(min_occurs="0")),
        ("wrong enum",lambda p:p["udp_datagram"]["error_codes"].append("OperationNotSupported")),
        ("required error code",lambda p:p["udp_datagram"]["wrapper_members"]["NMTOKEN"][1].update(min_occurs="1")),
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
    require(len(controls)==70,"negative control inventory")
    for name,mutate in controls:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_nls10(trial)
        except (ValueError,ValidationError): print("OK NLS V1.0 negative control rejected:",name)
        else: raise ValueError("NLS V1.0 negative control accepted: "+name)
    print("PASSED: NLS V1.0 0 addressed operations; 1 UDP data structure; 70 rejected controls; no probes")

def test_nls10_instances():
    """Exact selected XSD syntax only; no referent, estimate, route or provider verdict."""
    parser=etree.XMLParser(resolve_entities=False,no_network=True)
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX),parser))
    def wrap(inner,root=S+".Data"):
        return "<"+root+">"+inner+"</"+root+">"
    def elem(name,value):
        return "<"+name+">"+value+"</"+name+">"
    def typed(name,value,error=None):
        return elem(name,elem("Value",value)+(elem("ErrorCode",error) if error else ""))
    fields=["CurrentTripRef","NextPointRef","DistanceToNextPoint","NextStopPointRef","DistanceToNextStopPoint"]
    values=["Trip:1","Point-2","12.5","Stop_3","50"]
    parts=[typed(n,val) for n,val in zip(fields,values)]
    base="".join(parts)
    route=elem("RouteDeviation","onroute")
    location=elem("LocationState","AtStop")
    def replace(i,part):
        return "".join(parts[:i]+[part]+parts[i+1:])
    cases=[
        ("minimal",wrap(base),True),
        ("both optional direct enums",wrap(base+route+location),True),
        ("route only",wrap(base+route),True),
        ("location only",wrap(base+location),True),
        ("reference lexical only another token",wrap(replace(1,typed("NextPointRef","Point-999"))),True),
        ("negative distance lexical only",wrap(replace(2,typed("DistanceToNextPoint","-1.5"))),True),
        ("estimate error on reference",wrap(replace(1,typed("NextPointRef","Point-2","DataEstimated"))),True),
        ("estimate error on distance",wrap(replace(2,typed("DistanceToNextPoint","12.5","DataEstimated"))),True),
        ("all wrapped fields with codes lexical only",wrap("".join(typed(n,val,"DataEstimated") for n,val in zip(fields,values))+route+location),True),
        ("whitespace collapse NMTOKEN lexical only",wrap(replace(1,typed("NextPointRef","  Point-2  "))),True),
        ("wrong order",wrap(parts[1]+parts[0]+"".join(parts[2:])),False),
        ("duplicate next point",wrap(replace(1,parts[1]+parts[1])),False),
        ("CurrentPointRef alias",wrap(replace(1,typed("CurrentPointRef","Point-2"))),False),
        ("primitive next point",wrap(replace(1,elem("NextPointRef","Point-2"))),False),
        ("empty NMTOKEN",wrap(replace(1,typed("NextPointRef",""))),False),
        ("NMTOKEN internal space",wrap(replace(1,typed("NextPointRef","Point 2"))),False),
        ("NMTOKEN invalid slash",wrap(replace(1,typed("NextPointRef","Point/2"))),False),
        ("invalid double",wrap(replace(2,typed("DistanceToNextPoint","not-a-number"))),False),
        ("wrong distance unit attribute",wrap(replace(2,'<DistanceToNextPoint unit="m"><Value>12.5</Value></DistanceToNextPoint>')),False),
        ("wrong route case",wrap(base+elem("RouteDeviation","OnRoute")),False),
        ("invented location unknown",wrap(base+elem("LocationState","Unknown")),False),
        ("wrapped route enum",wrap(base+typed("RouteDeviation","onroute","DataEstimated")),False),
        ("wrapped location enum",wrap(base+typed("LocationState","AtStop","DataEstimated")),False),
        ("reversed optional enum order",wrap(base+location+route),False),
        ("duplicate route enum",wrap(base+route+route),False),
        ("unknown ErrorCode",wrap(replace(2,typed("DistanceToNextPoint","12.5","OperationNotSupported"))),False),
        ("duplicate ErrorCode",wrap(replace(2,elem("DistanceToNextPoint",elem("Value","12.5")+elem("ErrorCode","DataEstimated")+elem("ErrorCode","FaultData")))),False),
        ("GNSS root",wrap(base,"GNSSLocationService.Data"),False),
        ("Distance root",wrap(base,"DistanceLocationService.Data"),False),
        ("HTTP response root",wrap(base,S+".GetDataResponse"),False),
        ("HTTP error envelope",wrap(typed("OperationErrorMessage","Unavailable")),False),
        ("invented timestamp",wrap(typed("TimeStamp","2026-01-01T10:00:00Z")+base),False),
    ]
    for i,name in enumerate(fields):
        cases.append(("missing required "+name,wrap(replace(i,"")),False))
        cases.append(("missing Value "+name,wrap(replace(i,elem(name,elem("ErrorCode","DataEstimated")))),False))
    enumsets=load(NLS10)["profiles"][0]["udp_datagram"]["enum_values"]
    for typ,values in enumsets.items():
        for value in values:
            if typ=="RouteDeviationEnumeration":
                body=base+elem("RouteDeviation",value)
            elif typ=="LocationStateEnumeration":
                body=base+elem("LocationState",value)
            elif typ=="ErrorCodeEnumeration":
                body=replace(2,typed("DistanceToNextPoint","12.5",value))
            else:
                raise ValueError("unexpected enum "+typ)
            cases.append((typ+" "+value,wrap(body),True))
    require(len(cases)==56 and sum(expected for _,_,expected in cases)==24,"exact XML coverage")
    for label,xml,expected in cases:
        got=schema.validate(etree.fromstring(xml.encode(),parser))
        require(got==expected,"XML control "+label+" expected "+str(expected)+" actual "+str(got))
        print("OK NLS V1.0 XML control:",label, "PASS" if got else "FAIL as expected")
    print("PASSED: 56 exact selected NLS datagram-root XML controls (24 valid / 32 invalid)")

if __name__=="__main__":
    data=load(NLS10)
    verify_nls10(data)
    test_nls10_negative_controls(data)
    test_nls10_instances()
