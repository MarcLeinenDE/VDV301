#!/usr/bin/env python3
"""GNSS V1.0 reviewed UDP module; no addressed operations, offline only."""
from pathlib import Path
import copy
import hashlib
import json
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
GNSS10 = "sdk_manifest/service_operation_obligations_gnss_v10_v0.1.json"
GNSS10_SCHEMA = "sdk_manifest/service_operation_obligations_gnss_v10_v0.1.schema.json"
GNSS10_VALIDATOR = "tools/validate_service_operation_obligations_gnss_v10_v0_1.py"
S = "GNSSLocationService"
PID = "xsd:GNSSLocationService@1.0:official"
SX, CX, EX = "IBIS-IP_GNSSLocationService_V1.0.xsd", "IBIS-IP_common_V1.0.xsd", "IBIS-IP_Enumerations_V1.0.xsd"
BLOBS = {"IBIS-IP_GNSSLocationService_V1.0.xsd":"a74a22079af25cdd028a3e519019d9b3326d9971","IBIS-IP_common_V1.0.xsd":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c","IBIS-IP_Enumerations_V1.0.xsd":"a9bea5bc73003ed91ded8519db06c32c4067831d"}
PINS = {"GNSS_V1.0":"e6a19a333a6c149a2d4b726a189acf16a9891d85dd28a7c5b008cdf254b631f5","VDV301-2_V1.0_EN":"e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7","VDV301-2_V1.0_DE":"2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75","COMMON_V1.0":"a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf"}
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

def verify_gnss10(data):
    schema=load(GNSS10_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p=data["profiles"][0]
    require((p["profile_id"],p["service"],p["xsd_authority"],p["dependency_closure"])==(PID,S,"official",BLOBS),"exact GNSS identity")
    require(all(blob(f)==h for f,h in BLOBS.items()),"exact selected blobs")
    require(all(f in load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]["official"] for f in BLOBS),"official route")
    x,c,e=(ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require({n.get("schemaLocation") for n in x.findall("xs:include",NS)}=={CX,EX} and {n.get("schemaLocation") for n in c.findall("xs:include",NS)}=={EX} and not e.findall("xs:include",NS),"exact include closure")
    require([n.get("name") for n in x.findall("xs:complexType",NS)]==[S+".DataStructure"],"single named type")
    require(not x.findall("xs:group",NS),"no GNSS group")
    pairs=[(n.get("name"),n.get("type")) for n in x.findall("xs:element",NS)]
    require(pairs==[(S+".Data",S+".DataStructure")],"single exact service root")
    require(not c.findall("xs:element",NS) and not e.findall("xs:element",NS),"no inferred generic roots")
    u=p["udp_datagram"]
    require(u["payload_schema_ref"]=={"filename":SX,"root":S+".Data","type":S+".DataStructure","declaration_scope":"service_global_element"},"direct selected datagram")
    payload=[member("latitude","GNSSCoordinateStructure","1"),member("longitude","GNSSCoordinateStructure","1"),member("altitude","IBIS-IP.double","0"),member("time","IBIS-IP.time","0"),member("date","IBIS-IP.date","0"),member("SpeedOverGround","IBIS-IP.double","0"),member("SignalQuality","GNSSQualityEnumeration","0"),member("NumberOfSatellites","IBIS-IP.int","0"),member("HoriziontalDilutionOfPrecision","IBIS-IP.double","0"),member("VerticalDilutionOfPrecision","IBIS-IP.double","0"),member("TrackDegreeTrue","IBIS-IP.double","0"),member("TrackDegreeMagnetic","IBIS-IP.double","0"),member("GNSSType","GNSSTypeEnumeration","1"),member("GNSSCoordinateSystem","GNSSCoordinateSystemEnumeration","0")]
    require(u["payload_members"]==payload==members(x,S+".DataStructure","sequence"),"exact payload sequence and multiplicity")
    require(u["payload_compositor"]=="sequence" and not x.findall("xs:complexType/xs:choice",NS),"not HTTP response Choice")
    require(len(payload)==14 and sum(z["min_occurs"]=="1" for z in payload)==3,"exact 14 fields, three required")
    coordinate=[member("Degree","IBIS-IP.double"),member("Direction","IBIS-IP.string")]
    require(u["coordinate_members"]==coordinate==members(c,"GNSSCoordinateStructure","sequence"),"exact coordinate sequence")
    for typ in ("double","int","string","date","time"):
        expected=[member("Value","xs:"+typ),member("ErrorCode","ErrorCodeEnumeration","0")]
        require(u["wrapper_members"][typ]==expected==members(c,"IBIS-IP."+typ,"sequence"),"exact wrapper "+typ)
    enums=[z.get("value") for z in e.findall("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration",NS)]
    require(enums==u["error_codes"]==["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"exact error enum")
    expected_enums={"ErrorCodeEnumeration":["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"],"GNSSCoordinateSystemEnumeration":["CH1903","ETSR89","IERS","NAD27","NAD83","WGS84","WGS72","SGS85","P90"],"GNSSQualityEnumeration":["dGPS","Estimated","GPS","NotValid","Unknown"],"GNSSTypeEnumeration":["GPS","Glonass","Galileo","Beidou","IRNSS","other","DeadReckoning","MixedGNSSTypes"]}
    require(u["enum_values"]==expected_enums,"exact selected enum inventory")
    for typ,values in expected_enums.items():
        actual=[z.get("value") for z in e.findall("xs:simpleType[@name='"+typ+"']/xs:restriction/xs:enumeration",NS)]
        require(actual==values,"exact enum values "+typ)
        review=u["enum_review"][typ]
        documented=["Other" if typ=="GNSSTypeEnumeration" and z=="other" else z for z in values]
        require(review["documented_values_de"]==review["documented_values_en"]==documented and not review["normalization_allowed"],"bilingual literal comparison "+typ)
    require(sum(len(x) for x in expected_enums.values())==29,"29 exact enum values")
    require(u["identifier_conflict"]["finding_id"]=="LS-001" and u["identifier_conflict"]["selected_name"]=="HoriziontalDilutionOfPrecision" and u["identifier_conflict"]["documented_name"]=="HorizontalDilutionOfPrecision" and not u["identifier_conflict"]["alias_allowed"] and not u["identifier_conflict"]["absence_triggers_finding"],"no HDOP alias")
    require(u["enum_review"]["GNSSTypeEnumeration"]["related_findings"]==["CE-007"] and u["enum_review"]["GNSSCoordinateSystemEnumeration"]["documented_table_type_label"]=="GNSSCoordinateSystemsEnumeration","existing enum finding boundaries")
    bounds=u["semantic_boundaries"]
    require(u["units"]["altitude"] is u["units"]["SpeedOverGround"] is bounds["default_coordinate_system"] is bounds["time_zone_requirement"] is None,"unestablished units/default/timezone")
    require(not bounds["coordinate_range_constraint_established"] and not bounds["direction_enum_established"] and not bounds["semantic_numeric_verdict_allowed"] and not bounds["system_sntp_is_gnss_payload_timezone_rule"] and not bounds["raw_nmea_payload_allowed"],"no invented semantics")
    require(not u["error_context"]["network_location_tunnel_example_is_gnss_duty"] and u["discovery"]["port_selection_review"]["avoid_ports_inclusive"]==[0,1024] and not u["discovery"]["port_selection_review"]["hard_numeric_rejection_inferred"],"general guidance not GNSS fault")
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
    require({"LS-001","LS-003","CE-007","DRCOM10-007"}<={z["finding_id"] for z in records},"reuse historical identities")
    require(data["counts"]==dict(profiles=1,inventories_verified=1,operations_recorded=0,obligations_terminal=0,obligations_unresolved=0,automatic_probes_allowed=0,obligations_reviewed=0),"zero addressed operations, one verified profile")

def test_gnss10_negative_controls(data):
    controls=[
        ("wrong profile",lambda p:p.update(profile_id="xsd:GNSSLocationService@2.0:official")),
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
        ("optional latitude",lambda p:p["udp_datagram"]["payload_members"][0].update(min_occurs="0")),
        ("optional longitude",lambda p:p["udp_datagram"]["payload_members"][1].update(min_occurs="0")),
        ("optional GNSS type",lambda p:p["udp_datagram"]["payload_members"][12].update(min_occurs="0")),
        ("mandatory coordinate system",lambda p:p["udp_datagram"]["payload_members"][13].update(min_occurs="1")),
        ("mandatory HDOP",lambda p:p["udp_datagram"]["payload_members"][8].update(min_occurs="1")),
        ("HDOP spelling alias",lambda p:p["udp_datagram"]["payload_members"][8].update(name="HorizontalDilutionOfPrecision")),
        ("wrong latitude case",lambda p:p["udp_datagram"]["payload_members"][0].update(name="Latitude")),
        ("coordinate member missing",lambda p:p["udp_datagram"]["coordinate_members"].pop()),
        ("direction enum invented",lambda p:p["udp_datagram"]["coordinate_members"][1].update(type="DirectionEnumeration")),
        ("wrapped direct enum",lambda p:p["udp_datagram"]["payload_members"][12].update(type="IBIS-IP.string")),
        ("enum case alias",lambda p:p["udp_datagram"]["enum_values"]["GNSSTypeEnumeration"].append("Other")),
        ("coordinate system alias",lambda p:p["udp_datagram"]["enum_values"]["GNSSCoordinateSystemEnumeration"].append("ETRS89")),
        ("quality alias",lambda p:p["udp_datagram"]["enum_values"]["GNSSQualityEnumeration"].append("DGPS")),
        ("PDF enum silently corrected",lambda p:p["udp_datagram"]["enum_review"]["GNSSTypeEnumeration"].update(documented_values_en=p["udp_datagram"]["enum_values"]["GNSSTypeEnumeration"])),
        ("enum normalization",lambda p:p["udp_datagram"]["enum_review"]["GNSSTypeEnumeration"].update(normalization_allowed=True)),
        ("HDOP absence trigger",lambda p:p["udp_datagram"]["identifier_conflict"].update(absence_triggers_finding=True)),
        ("invented speed unit",lambda p:p["udp_datagram"]["units"].update(SpeedOverGround="km/h")),
        ("invented altitude unit",lambda p:p["udp_datagram"]["units"].update(altitude="m")),
        ("invented default coordinate system",lambda p:p["udp_datagram"]["semantic_boundaries"].update(default_coordinate_system="WGS84")),
        ("invented timezone",lambda p:p["udp_datagram"]["semantic_boundaries"].update(time_zone_requirement="UTC")),
        ("invented geographic range",lambda p:p["udp_datagram"]["semantic_boundaries"].update(coordinate_range_constraint_established=True)),
        ("raw NMEA payload",lambda p:p["udp_datagram"]["semantic_boundaries"].update(raw_nmea_payload_allowed=True)),
        ("NLS tunnel duty imported",lambda p:p["udp_datagram"]["error_context"].update(network_location_tunnel_example_is_gnss_duty=True)),
        ("port guidance hard reject",lambda p:p["udp_datagram"]["discovery"]["port_selection_review"].update(hard_numeric_rejection_inferred=True)),
        ("wrong enum source page",lambda p:p["udp_datagram"]["enum_review"]["GNSSTypeEnumeration"]["evidence"][1].update(printed_pages=[115])),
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
    require(len(controls)==62,"negative control inventory")
    for name,mutate in controls:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try: verify_gnss10(trial)
        except (ValueError,ValidationError): print("OK GNSS V1.0 negative control rejected:",name)
        else: raise ValueError("GNSS V1.0 negative control accepted: "+name)
    print("PASSED: GNSS V1.0 0 addressed operations; 1 UDP data structure; 62 rejected controls; no probes")

def test_gnss10_instances():
    """Exact selected XSD syntax only; no geographic, timing or provider verdict."""
    parser=etree.XMLParser(resolve_entities=False,no_network=True)
    schema=etree.XMLSchema(etree.parse(str(ROOT/SX),parser))
    def wrap(inner,root=S+".Data"):
        return "<"+root+">"+inner+"</"+root+">"
    def elem(name,value):
        return "<"+name+">"+value+"</"+name+">"
    def typed(name,value,error=None):
        return elem(name,elem("Value",value)+(elem("ErrorCode",error) if error else ""))
    def coord(name,degree,direction,error=None):
        return elem(name,typed("Degree",degree,error)+typed("Direction",direction))
    lat,lon=coord("latitude","50.8","N"),coord("longitude","6.9","E")
    typ=elem("GNSSType","GPS")
    hdop=typed("HoriziontalDilutionOfPrecision","1.2")
    full=lat+lon+typed("altitude","55")+typed("time","10:00:00Z")+typed("date","2026-01-01Z")+typed("SpeedOverGround","12.5")+elem("SignalQuality","GPS")+typed("NumberOfSatellites","8")+hdop+typed("VerticalDilutionOfPrecision","2.1")+typed("TrackDegreeTrue","10")+typed("TrackDegreeMagnetic","11")+typ+elem("GNSSCoordinateSystem","WGS84")
    cases=[
        ("minimal",wrap(lat+lon+typ),True),
        ("all fourteen fields",wrap(full),True),
        ("typed coordinate error",wrap(coord("latitude","50.8","N","DataEstimated")+lon+typ),True),
        ("out of geographic range lexical only",wrap(coord("latitude","999","N")+lon+typ),True),
        ("empty direction lexical only",wrap(coord("latitude","50.8","")+lon+typ),True),
        ("time without timezone lexical only",wrap(lat+lon+typed("time","10:00:00")+typ),True),
        ("missing latitude",wrap(lon+typ),False),
        ("missing longitude",wrap(lat+typ),False),
        ("missing GNSSType",wrap(lat+lon),False),
        ("missing Degree",wrap(elem("latitude",typed("Direction","N"))+lon+typ),False),
        ("missing Direction",wrap(elem("latitude",typed("Degree","50.8"))+lon+typ),False),
        ("reversed coordinate members",wrap(elem("latitude",typed("Direction","N")+typed("Degree","50.8"))+lon+typ),False),
        ("primitive Degree",wrap(elem("latitude",elem("Degree","50.8")+typed("Direction","N"))+lon+typ),False),
        ("error-only Degree",wrap(elem("latitude",elem("Degree",elem("ErrorCode","FaultData"))+typed("Direction","N"))+lon+typ),False),
        ("wrong root sequence",wrap(lon+lat+typ),False),
        ("duplicate latitude",wrap(lat+lat+lon+typ),False),
        ("duplicate GNSSType",wrap(lat+lon+typ+typ),False),
        ("PDF HDOP spelling",wrap(lat+lon+typed("HorizontalDilutionOfPrecision","1.2")+typ),False),
        ("PDF GNSSType Other",wrap(lat+lon+elem("GNSSType","Other")),False),
        ("wrong WGS84 case",wrap(lat+lon+typ+elem("GNSSCoordinateSystem","Wgs84")),False),
        ("normalized ETSR89",wrap(lat+lon+typ+elem("GNSSCoordinateSystem","ETRS89")),False),
        ("wrong dGPS case",wrap(lat+lon+elem("SignalQuality","DGPS")+typ),False),
        ("wrapped quality",wrap(lat+lon+typed("SignalQuality","GPS")+typ),False),
        ("wrapped GNSSType",wrap(lat+lon+typed("GNSSType","GPS")),False),
        ("Beacon response root",wrap(lat+lon+typ,"BeaconLocationService.GetDataResponse"),False),
        ("Distance datagram root",wrap(lat+lon+typ,"DistanceLocationService.Data"),False),
        ("invented timestamp",wrap(typed("TimeStamp","2026-01-01T10:00:00Z")+lat+lon+typ),False),
        ("HTTP error envelope",wrap(typed("OperationErrorMessage","Unavailable")),False),
        ("invalid double",wrap(lat+lon+typed("altitude","bad")+typ),False),
        ("fractional satellites",wrap(lat+lon+typed("NumberOfSatellites","1.5")+typ),False),
        ("int overflow",wrap(lat+lon+typed("NumberOfSatellites","2147483648")+typ),False),
        ("invalid date",wrap(lat+lon+typed("date","2026-02-31")+typ),False),
        ("invalid time",wrap(lat+lon+typed("time","25:00:00")+typ),False),
        ("unknown ErrorCode",wrap(coord("latitude","50.8","N","OperationNotSupported")+lon+typ),False),
        ("raw NMEA invented",wrap(lat+lon+elem("NMEA","text")+typ),False),
    ]
    enumsets=load(GNSS10)["profiles"][0]["udp_datagram"]["enum_values"]
    for typ_name,values in enumsets.items():
        for value in values:
            if typ_name=="GNSSTypeEnumeration":
                body=lat+lon+elem("GNSSType",value)
            elif typ_name=="GNSSCoordinateSystemEnumeration":
                body=lat+lon+typ+elem("GNSSCoordinateSystem",value)
            elif typ_name=="GNSSQualityEnumeration":
                body=lat+lon+elem("SignalQuality",value)+typ
            elif typ_name=="ErrorCodeEnumeration":
                body=coord("latitude","50.8","N",value)+lon+typ
            else:
                raise ValueError("unexpected enum "+typ_name)
            cases.append((typ_name+" "+value,wrap(body),True))
    require(len(cases)==64 and sum(expected for _,_,expected in cases)==35,"exact XML coverage")
    for label,xml,expected in cases:
        got=schema.validate(etree.fromstring(xml.encode(),parser))
        require(got==expected,"XML control "+label+" expected "+str(expected)+" actual "+str(got))
        print("OK GNSS V1.0 XML control:",label, "PASS" if got else "FAIL as expected")
    print("PASSED: 64 exact selected GNSS datagram-root XML controls (35 valid / 29 invalid)")

if __name__=="__main__":
    data=load(GNSS10)
    verify_gnss10(data)
    test_gnss10_negative_controls(data)
    test_gnss10_instances()
