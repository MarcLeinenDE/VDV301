#!/usr/bin/env python3
"""Phase C catalog and independent SMS inventory gate. No runtime verdict or invocation."""
from __future__ import annotations
import copy
import hashlib
import json
from itertools import product
from validate_service_operation_obligations_v0_1 import condition_truth
from validate_subscription_family_model_v0_1 import validate_subscription_family_model
from validate_service_operation_obligations_door_v0_1 import DOOR, DOOR_SCHEMA, DOOR_VALIDATOR, verify_door, test_door_negative_controls
from validate_service_operation_obligations_pcs_v0_1 import PCS, PCS_SCHEMA, PCS_VALIDATOR, verify_pcs, test_pcs_negative_controls
from validate_service_operation_obligations_pcs_v10_v0_1 import PCS10, PCS10_SCHEMA, PCS10_VALIDATOR, verify_pcs10, test_pcs10_negative_controls
from validate_service_operation_obligations_sysmgmt_v10_v0_1 import SYSMGMT, SYSMGMT_SCHEMA, SYSMGMT_VALIDATOR, verify_sysmgmt, test_sysmgmt_negative_controls
from validate_service_operation_obligations_sds_v10_v0_1 import SDS10, SDS10_SCHEMA, SDS10_VALIDATOR, verify_sds10, test_sds10_conditions, test_sds10_negative_controls
from validate_service_operation_obligations_sds_v20_v0_1 import SDS20, SDS20_SCHEMA, SDS20_VALIDATOR, verify_sds20, test_sds20_conditions, test_sds20_negative_controls
from validate_service_operation_obligations_cis_v10_v0_1 import CIS10, CIS10_SCHEMA, CIS10_VALIDATOR, verify_cis10, test_cis10_negative_controls
from validate_service_operation_obligations_cis_v20_v0_1 import CIS20, CIS20_SCHEMA, CIS20_VALIDATOR, verify_cis20, test_cis20_negative_controls
from validate_service_operation_obligations_cis_v22_v0_1 import CIS22, CIS22_SCHEMA, CIS22_VALIDATOR, verify_cis22, test_cis22_negative_controls
from validate_service_operation_obligations_cis_v23_v0_1 import CIS23, CIS23_SCHEMA, CIS23_VALIDATOR, verify_cis23, test_cis23_negative_controls
from validate_service_operation_obligations_cis_v24_v0_1 import CIS24, CIS24_SCHEMA, CIS24_VALIDATOR, verify_cis24, test_cis24_negative_controls
from validate_service_operation_obligations_jis_v10_v0_1 import JIS10, JIS10_SCHEMA, JIS10_VALIDATOR, verify_jis10, test_jis10_negative_controls
from validate_service_operation_obligations_bls_v10_v0_1 import BLS10, BLS10_SCHEMA, BLS10_VALIDATOR, verify_bls10, test_bls10_negative_controls, test_bls10_instances
from validate_service_operation_obligations_dls_v10_v0_1 import DLS10, DLS10_SCHEMA, DLS10_VALIDATOR, verify_dls10, test_dls10_negative_controls, test_dls10_instances
from validate_service_operation_obligations_gnss_v10_v0_1 import GNSS10, GNSS10_SCHEMA, GNSS10_VALIDATOR, verify_gnss10, test_gnss10_negative_controls, test_gnss10_instances
from validate_service_operation_obligations_nls_v10_v0_1 import NLS10, NLS10_SCHEMA, NLS10_VALIDATOR, verify_nls10, test_nls10_negative_controls, test_nls10_instances
from validate_service_operation_obligations_tkt_v10_v0_1 import TKT10, TKT10_SCHEMA, TKT10_VALIDATOR, verify_tkt10, test_tkt10_negative_controls
from validate_service_operation_obligations_tvs_v21_v0_1 import TVS21, TVS21_SCHEMA, TVS21_VALIDATOR, verify_tvs21, test_tvs21_negative_controls
from validate_service_operation_obligations_tvs_v22_v0_1 import TVS22, TVS22_SCHEMA, TVS22_VALIDATOR, verify_tvs22, test_tvs22_negative_controls, test_tvs22_xml_controls
from validate_service_operation_obligations_tsd_v21_v0_1 import TSD21, TSD21_SCHEMA, TSD21_VALIDATOR, verify_tsd21, test_tsd21_negative_controls, test_tsd21_xml_controls, test_tsd21_scoped_controls
from validate_service_operation_obligations_tsd_v22_v0_1 import TSD22, TSD22_SCHEMA, TSD22_VALIDATOR, verify_tsd22, test_tsd22_negative_controls, test_tsd22_xml_controls, test_tsd22_scoped_controls
from validate_service_operation_obligations_tsi_v21_v0_1 import TSI21, TSI21_SCHEMA, TSI21_VALIDATOR, verify_tsi21, test_tsi21_negative_controls, test_tsi21_xml
from validate_service_operation_obligations_tsi_v22_v0_1 import TSI22, TSI22_SCHEMA, TSI22_VALIDATOR, verify_tsi22, test_tsi22_negative_controls, test_tsi22_xml, test_tsi22_report_scope
from validate_service_operation_obligations_tsm_v21_v0_1 import TSM21, TSM21_SCHEMA, TSM21_VALIDATOR, verify_tsm21, test_tsm21_negative_controls, test_tsm21_xml, test_tsm21_conditions
from validate_service_operation_obligations_tsm_v22_v0_1 import TSM22, TSM22_SCHEMA, TSM22_VALIDATOR, verify_tsm22, test_tsm22_negative_controls, test_tsm22_xml, test_tsm22_conditions, test_tsm22_report_scope
from validate_service_operation_obligations_vds_v20_v0_1 import verify_vds20, test_vds20_negative_controls, test_vds20_xml
from validate_service_operation_obligations_vls_v20_v0_1 import verify_vls20, test_vls20_negative_controls, test_vls20_xml
from validate_service_operation_obligations_vrs_v20_v0_1 import verify_vrs20, test_vrs20_negative_controls, test_vrs20_xml
from validate_service_operation_obligations_vrs_v24_v0_1 import verify_vrs24, test_vrs24_negative_controls, test_vrs24_xml
from validate_service_operation_obligations_ara_v24_v0_1 import verify_ara24, test_ara24_negative_controls, test_ara24_xml, test_dms_route_xml
from pathlib import Path
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
CATALOG, CAT_SCHEMA = "sdk_manifest/service_operation_obligations_v0.2.json", "sdk_manifest/service_operation_obligations_v0.2.schema.json"
DMS, DMS_SCHEMA = "sdk_manifest/service_operation_obligations_v0.1.json", "sdk_manifest/service_operation_obligations_v0.1.schema.json"
SMS, SMS_SCHEMA = "sdk_manifest/service_operation_obligations_sms_v0.1.json", "sdk_manifest/service_operation_obligations_sms_v0.1.schema.json"
VALIDATOR = "tools/validate_service_operation_obligations_v0_2.py"
VDS20, VDS20_SCHEMA, VDS20_VALIDATOR = "sdk_manifest/service_operation_obligations_vds_v20_v0.1.json", "sdk_manifest/service_operation_obligations_vds_v20_v0.1.schema.json", "tools/validate_service_operation_obligations_vds_v20_v0_1.py"
VLS20, VLS20_SCHEMA, VLS20_VALIDATOR = "sdk_manifest/service_operation_obligations_vls_v20_v0.1.json", "sdk_manifest/service_operation_obligations_vls_v20_v0.1.schema.json", "tools/validate_service_operation_obligations_vls_v20_v0_1.py"
VRS20, VRS20_SCHEMA, VRS20_VALIDATOR = "sdk_manifest/service_operation_obligations_vrs_v20_v0.1.json", "sdk_manifest/service_operation_obligations_vrs_v20_v0.1.schema.json", "tools/validate_service_operation_obligations_vrs_v20_v0_1.py"
VRS24, VRS24_SCHEMA, VRS24_VALIDATOR = "sdk_manifest/service_operation_obligations_vrs_v24_v0.1.json", "sdk_manifest/service_operation_obligations_vrs_v24_v0.1.schema.json", "tools/validate_service_operation_obligations_vrs_v24_v0_1.py"
ARA24, ARA24_SCHEMA, ARA24_VALIDATOR = "sdk_manifest/service_operation_obligations_ara_v24_v0.1.json", "sdk_manifest/service_operation_obligations_ara_v24_v0.1.schema.json", "tools/validate_service_operation_obligations_ara_v24_v0_1.py"
SX, CX, EX = "IBIS-IP_SystemMonitoringService_V2.2.xsd", "IBIS-IP_common_V2.2.xsd", "IBIS-IP_Enumerations_V2.2.xsd"
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
FAMILIES = ("DeviceStatus", "ServiceStatus")
VERBS = ("Get", "Subscribe", "Unsubscribe")
EXPECTED_BLOBS = {"IBIS-IP_SystemMonitoringService_V2.2.xsd":"d8d3011965fcf7c5c15ecd6f0d7e917a3f9e6d3c","IBIS-IP_common_V2.2.xsd":"468fee6d177e7185dbcd5d3f90cfb114e29e01ae","IBIS-IP_Enumerations_V2.2.xsd":"2a23b512379b18e8f122ac1272cef8229fb86283"}
DMS_BLOBS = {DMS: "0a4afc7e362875a083356388c6dcd812b8383ef9", DMS_SCHEMA: "555dbf6b70ceda9d722a01da198de00a688a871e"}
DISPATCH = {
    DMS: ("DeviceManagementService", DMS_SCHEMA, "tools/validate_service_operation_obligations_v0_1.py"),
    SMS: ("SystemMonitoringService", SMS_SCHEMA, VALIDATOR),
    DOOR: ("DoorStateService", DOOR_SCHEMA, DOOR_VALIDATOR),
    PCS: ("PassengerCountingService", PCS_SCHEMA, PCS_VALIDATOR),
    PCS10: ("PassengerCountingService", PCS10_SCHEMA, PCS10_VALIDATOR),
    SYSMGMT: ("SystemManagementService", SYSMGMT_SCHEMA, SYSMGMT_VALIDATOR),
    SDS10: ("SystemDocumentationService", SDS10_SCHEMA, SDS10_VALIDATOR),
    SDS20: ("SystemDocumentationService", SDS20_SCHEMA, SDS20_VALIDATOR),
    CIS10: ("CustomerInformationService", CIS10_SCHEMA, CIS10_VALIDATOR),
    CIS20: ("CustomerInformationService", CIS20_SCHEMA, CIS20_VALIDATOR),
    CIS22: ("CustomerInformationService", CIS22_SCHEMA, CIS22_VALIDATOR),
    CIS23: ("CustomerInformationService", CIS23_SCHEMA, CIS23_VALIDATOR),
    CIS24: ("CustomerInformationService", CIS24_SCHEMA, CIS24_VALIDATOR),
    JIS10: ("JourneyInformationService", JIS10_SCHEMA, JIS10_VALIDATOR),
    BLS10: ("BeaconLocationService", BLS10_SCHEMA, BLS10_VALIDATOR),
    DLS10: ("DistanceLocationService", DLS10_SCHEMA, DLS10_VALIDATOR),
    GNSS10: ("GNSSLocationService", GNSS10_SCHEMA, GNSS10_VALIDATOR),
    NLS10: ("NetworkLocationService", NLS10_SCHEMA, NLS10_VALIDATOR),
    TKT10: ("TicketingService", TKT10_SCHEMA, TKT10_VALIDATOR),
    TVS21: ("TicketValidationService", TVS21_SCHEMA, TVS21_VALIDATOR),
    TVS22: ("TicketValidationService", TVS22_SCHEMA, TVS22_VALIDATOR),
    TSD21: ("TrainSetDataService", TSD21_SCHEMA, TSD21_VALIDATOR),
    TSD22: ("TrainSetDataService", TSD22_SCHEMA, TSD22_VALIDATOR),
    TSI21: ("TrainSetInformationService", TSI21_SCHEMA, TSI21_VALIDATOR),
    TSI22: ("TrainSetInformationService", TSI22_SCHEMA, TSI22_VALIDATOR),
    TSM21: ("TrainSetManagementService", TSM21_SCHEMA, TSM21_VALIDATOR),
    TSM22: ("TrainSetManagementService", TSM22_SCHEMA, TSM22_VALIDATOR),
    VDS20: ("VideoDisplayService", VDS20_SCHEMA, VDS20_VALIDATOR),
    VLS20: ("VideoLiveService", VLS20_SCHEMA, VLS20_VALIDATOR),
    VRS20: ("VideoRecordingService", VRS20_SCHEMA, VRS20_VALIDATOR),
    VRS24: ("VideoRecordingService", VRS24_SCHEMA, VRS24_VALIDATOR),
    ARA24: ("AnalogRadioService", ARA24_SCHEMA, ARA24_VALIDATOR),
}

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)

def git_blob(path):
    raw = (ROOT / path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def validate_schema(data, path):
    schema = load(path)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)

def validate_locator(loc, allowed, pins):
    require(loc["source_id"] in allowed, "locator outside exact profile sources")
    require(loc["sha256"] == pins[loc["source_id"]]["expected_sha256"], "locator pin mismatch")

def rows_counts(profiles):
    rows = [o for p in profiles for o in p["operations"]]
    require(all(o["obligation"] in {"MANDATORY","OPTIONAL","CONDITIONAL","NOT_APPLICABLE","UNRESOLVED"} for o in rows), "invalid obligation")
    return dict(profiles=len(profiles),
                inventories_verified=sum(p["inventory_state"] in ("inventory_verified","structural_inventory_verified") for p in profiles),
                operations_recorded=len(rows),
                obligations_terminal=sum(o["obligation"] != "UNRESOLVED" for o in rows),
                obligations_unresolved=sum(o["obligation"] == "UNRESOLVED" for o in rows),
                automatic_probes_allowed=sum(o["automatic_probe_allowed"] for o in rows),
                obligations_reviewed=sum(o["review_state"] in ("obligation_verified","obligation_reviewed_unresolved") for o in rows))

def global_elements(root):
    return {e.attrib["name"]: e.attrib["type"] for e in root.findall("xs:element", NS)}

def members(root, typename, compositor):
    t = root.find(f"xs:complexType[@name='{typename}']", NS)
    require(t is not None, "missing type " + typename)
    node = t.find("xs:" + compositor, NS)
    require(node is not None, "wrong compositor " + typename)
    return [(e.get("name"), e.get("type"), e.get("minOccurs", "1"), e.get("maxOccurs", "1")) for e in node.findall("xs:element", NS)]

def verify_sms(sms):
    validate_schema(sms, SMS_SCHEMA)
    p = sms["profiles"][0]
    require(p["dependency_closure"] == EXPECTED_BLOBS and p["service_xsd_blob"] == EXPECTED_BLOBS[SX], "SMS exact dependency identities")
    authority = load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]
    require(all(name in authority["official"] for name in EXPECTED_BLOBS), "SMS exact official authority")
    for filename, expected in EXPECTED_BLOBS.items():
        require(git_blob(filename) == expected, "stored blob mismatch " + filename)
    roots = {f: ET.parse(ROOT / f).getroot() for f in EXPECTED_BLOBS}
    require({e.get("schemaLocation") for e in roots[SX].findall("xs:include", NS)} == {CX,EX}, "exact SMS includes")
    group = roots[SX].find("xs:group[@name='SystemMonitoringServiceGroup']/xs:sequence", NS)
    require(group is not None, "SMS group missing")
    group_map = {e.attrib["name"]: e.attrib["type"] for e in group.findall("xs:element", NS)}
    expected_globals = {"SystemMonitoringService.Get"+f+"Response":"SystemMonitoringService.Get"+f+"ResponseStructure" for f in FAMILIES}
    require(group_map == expected_globals and global_elements(roots[SX]) == expected_globals, "two exact response-only SMS group/globals")
    common = global_elements(roots[CX])
    for verb in ("Subscribe", "Unsubscribe"):
        for suffix in ("Request","Response"):
            root = verb+suffix
            require(common.get(root) == root+"Structure", "generic Common root/type " + root)
    require(members(roots[CX],"IBIS-IP.string","sequence") == [("Value","xs:string","1","1"),("ErrorCode","ErrorCodeEnumeration","0","1")], "exact operation error wrapper")
    enum = roots[EX].find("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction", NS)
    require(enum is not None and "OperationNotSupported" in {e.get("value") for e in enum.findall("xs:enumeration", NS)}, "selected enum token exists")
    for verb in ("Subscribe","Unsubscribe"):
        require(members(roots[CX],verb+"RequestStructure","sequence") == [("Client-IP-Address","IBIS-IP.string","1","1"),("ReplyPort","IBIS-IP.int","0","1"),("ReplyPath","IBIS-IP.string","0","1")], "exact request fields "+verb)
    require(members(roots[CX],"SubscribeResponseStructure","sequence") == [("Active","IBIS-IP.boolean","0","1"),("Heartbeat","IBIS-IP.duration","0","1"),("OperationErrorMessage","IBIS-IP.string","0","1")], "exact Subscribe response")
    require(members(roots[CX],"UnsubscribeResponseStructure","sequence") == [("Active","IBIS-IP.boolean","1","1"),("OperationErrorMessage","IBIS-IP.string","0","1")], "exact Unsubscribe response")
    pins = {x["source_id"]:x for x in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    for loc in p["service_presence"]["evidence"]:
        validate_locator(loc, {"SMS_V2.2"}, pins)
    require([loc["printed_pages"] for loc in p["service_presence"]["evidence"]] == [[7],[8]], "bilingual scope pages")
    expected = [v+f for f in FAMILIES for v in VERBS]
    require([o["operation"] for o in p["operations"]] == expected, "exact six printed Table 1 operations; no SystemStatus alias")
    for row in p["operations"]:
        name = row["operation"]
        verb = next(v for v in VERBS if name.startswith(v))
        family = name[len(verb):]
        get, sub = verb == "Get", verb == "Subscribe"
        root = "SystemMonitoringService."+name+"Response" if get else verb+"Response"
        req = None if get else {"filename":CX,"root":verb+"Request","type":verb+"RequestStructure"}
        resp = {"filename":SX if get else CX,"root":root,"type":root+"Structure"}
        require(row["data_family"] == family and row["operation_kind"] == ("query" if get else "subscribe" if sub else "unsubscribe"), "exact role/data family "+name)
        require(row["request_schema_ref"] == req and row["immediate_response_schema_ref"] == resp, "exact request/immediate root binding "+name)
        require(row["documented_request_type"] == (None if get else req["type"]) and row["documented_response_type"] == resp["type"], "exact documented types "+name)
        require(row["transport_method"] == ("GET" if get else "POST"), "exact HTTP convention "+name)
        validate_locator(row["inventory_locator"], {"SMS_V2.2"}, pins)
        require(row["inventory_locator"]["printed_pages"] == [9] and row["inventory_locator"]["section"] == "2.1 Operationen SystemMonitoringService" and row["inventory_locator"]["table"] == "Tabelle 1", "actual Table1 locator")
        for loc in row["transport_locators"]:
            validate_locator(loc, {"VDV301-2_GC_V2.2"}, pins)
        require([loc["printed_pages"] for loc in row["transport_locators"]] == [[35,36],[44,45]], "transport body evidence")
        require(row["xsd_structure"] == {"service_group_members":[root] if get else [],"service_global_elements":[root] if get else [],"common_types":[] if get else [req["type"],resp["type"]]}, "exact structural linkage "+name)
        require(row["response_context"]["compositor"] == ("choice" if get else "sequence"), "exact response compositor "+name)
        if get:
            data = "SystemMonitoringService."+name+"ResponseData"
            require(members(roots[SX],root+"Structure","choice") == [(data,data+"Structure","1","1"),("OperationErrorMessage","IBIS-IP.string","1","1")], "exact Get response choice "+name)
            value = "DeviceSpecificationWithStateList" if family == "DeviceStatus" else "ServiceIdentificationWithStateList"
            require(members(roots[SX],data+"Structure","sequence") == [("TimeStamp","IBIS-IP.dateTime","1","1"),(value,value+"Structure","1","1")], "exact aggregate data "+name)
        callback = row["callback_context"]
        require((callback is not None) == sub, "callback context only for registration "+name)
        if callback is not None:
            for loc in callback["evidence"]:
                validate_locator(loc, {"VDV301-2_GC_V2.2"}, pins)
        require(row["probe_policy"] == ("passive_only" if get else "explicit_opt_in_required"), "conservative probe policy")
        peer = lambda verb: {"fact":"same_provider.same_profile.confirmed_support."+verb+family,"equals":True}
        expected_condition = {"any":[peer("Subscribe"),peer("Unsubscribe")]} if get else peer("Unsubscribe" if sub else "Subscribe")
        require(row["condition"] == expected_condition, "exact asymmetric individual peer trigger "+name)
        require(row["normative_review"]["reason"] == ("Either confirmed same-family Subscribe or Unsubscribe requires Get under both language tracks." if get else "Confirmed opposite subscription operation requires this operation under both language tracks. Get alone establishes a group disjunction, not an individual trigger."), "explicit Get-only disjunction boundary "+name)
        for loc in row["obligation_evidence"]:
            validate_locator(loc, {"SMS_V2.2","VDV301-2_GC_V2.2"}, pins)
    scope = p["normative_scope_review"]
    for rule in scope["group_support_rules"]:
        for loc in rule["evidence"]:
            validate_locator(loc, {"SMS_V2.2","VDV301-2_GC_V2.2"}, pins)
    for loc in scope["evidence"]:
        validate_locator(loc, {"SMS_V2.2","VDV301-2_GC_V2.2"}, pins)
    require(sms["counts"] == rows_counts(sms["profiles"]), "SMS counts derived from rows")

def verify_catalog(cat, dms, sms, door, pcs, pcs10, sysmgmt, sds10, sds20, cis10, cis20, cis22, cis23, cis24, jis10, bls10, dls10, gnss10, nls10, tkt10, tvs21, tvs22, tsd21, tsd22, tsi21, tsi22, tsm21, tsm22, vds20, vls20, vrs20, vrs24, ara24):
    validate_schema(cat, CAT_SCHEMA)
    require(cat["policy"] == dms["policy"], "preserved fail-closed policy")
    for path, digest in DMS_BLOBS.items():
        require(git_blob(path) == digest, "DMS baseline bytes unchanged " + path)
    require(dms["counts"] == rows_counts(dms["profiles"]), "DMS derived counts")
    verify_sms(sms)
    verify_door(door)
    verify_pcs(pcs)
    verify_pcs10(pcs10)
    verify_sysmgmt(sysmgmt)
    verify_sds10(sds10)
    verify_sds20(sds20)
    verify_cis10(cis10)
    verify_cis20(cis20)
    verify_cis22(cis22)
    verify_cis23(cis23)
    verify_cis24(cis24)
    verify_jis10(jis10)
    verify_bls10(bls10)
    verify_dls10(dls10)
    verify_gnss10(gnss10)
    verify_nls10(nls10)
    verify_tkt10(tkt10)
    verify_tvs21(tvs21)
    verify_tvs22(tvs22)
    verify_tsd21(tsd21)
    verify_tsd22(tsd22)
    verify_tsi21(tsi21)
    verify_tsi22(tsi22)
    verify_tsm21(tsm21)
    verify_tsm22(tsm22)
    verify_vds20(vds20)
    verify_vls20(vls20)
    verify_vrs20(vrs20)
    verify_vrs24(vrs24)
    verify_ara24(ara24)
    require(git_blob(ARA24)=="876b28f991e94ca92a06d03b8f32fcbe2dd2696c" and git_blob(ARA24_SCHEMA)=="67fe3302bcd9e1acf5ee973084cc4b73a99a0b97" and git_blob(ARA24_VALIDATOR)=="7d52185c3978e88e7581728c6064b44a0dac2fbf", "accepted ARA V2.4 candidate staging bytes unchanged")
    require(git_blob(VRS24)=="a96baa7937a2b558b94a01db352154fb3cb80e41" and git_blob(VRS24_SCHEMA)=="7c3d6a12607da51a924155483c37a15281516797" and git_blob(VRS24_VALIDATOR)=="cde6e1e4a575f7c935b3da47891efdb13ebb9fb2", "accepted VRS V2.4 candidate staging bytes unchanged")
    require(git_blob(VRS20)=="927777b54f18e52d8830c670db2e68be8e41641c" and git_blob(VRS20_SCHEMA)=="f388725dde88c1525edd2ad48f9b71c1830aa04d" and git_blob(VRS20_VALIDATOR)=="4359269b51c30ba8a2e92178d3154f9785233379", "accepted VRS V2.0 staging bytes unchanged")
    require(git_blob(VLS20)=="5e185b82166d3f69e9fad63ec55e92ca23a30082" and git_blob(VLS20_SCHEMA)=="a8308c427651db9683bee062d49100301e566797" and git_blob(VLS20_VALIDATOR)=="37f654e04d6751a988fbcdf837c10b99d3accfdc", "accepted VLS V2.0 staging bytes unchanged")
    require(git_blob(VDS20)=="8c95a7ee908180c1a30c28da979a947c382abce5" and git_blob(VDS20_SCHEMA)=="65aaeb45f057869cae3e999f2d68a5813bab3d98" and git_blob(VDS20_VALIDATOR)=="deba42d9a1ade42455f2ccf5174006cf3cb6d55d", "accepted VDS V2.0 staging bytes unchanged")
    require(git_blob(TSM22)=="38c645cea5b2c8ff32d43675322f40bd593d2e9d" and git_blob(TSM22_SCHEMA)=="ac3c9effd12e3c2a983402ba838b909a680af869" and git_blob(TSM22_VALIDATOR)=="3f9926b51af733cfbeae09b829bafc1bd662898e", "accepted TSM V2.2 staging bytes unchanged")
    require(git_blob(TSM21)=="95eb99b1b4885383f320bfd50cfa056c7027d337" and git_blob(TSM21_SCHEMA)=="84532e3731a3d7c434506a1ba991ae2ffb12803b" and git_blob(TSM21_VALIDATOR)=="0ad1f077521cf0606b9d9d8b204210a4689319a5", "accepted TSM V2.1 staging bytes unchanged")
    require(git_blob(TSI22)=="41ce460c499a1f170f9e6ed8b9a4aaa65d6b1435" and git_blob(TSI22_SCHEMA)=="5726f1f8f5ca2a74d5c1dd3a826f14415112b283" and git_blob(TSI22_VALIDATOR)=="9593fdc831361ac6c6e542eca19e6db5649f5d4d", "accepted TSI V2.2 staging bytes unchanged")
    require(git_blob(TSI21)=="2a493d1c5783866e24d2542f162102a9ab77d63d" and git_blob(TSI21_SCHEMA)=="219f94d2dffc1f382036816b80bd5a069f2fc463" and git_blob(TSI21_VALIDATOR)=="f14bd9a9a5c69f0860194420239d45f646cfd227", "accepted TSI V2.1 staging bytes unchanged")
    require(git_blob(TSD22)=="7e076b93b91be91f5769774cf353ee27838e3045" and git_blob(TSD22_SCHEMA)=="56aa4a15466a00d61ee1a3c164f3cec67b28a72b" and git_blob(TSD22_VALIDATOR)=="2350a5c57707f01ad311b7b9ecec06cbf258085c", "accepted TSD V2.2 staging bytes unchanged")
    require(git_blob("sdk_manifest/subscription_family_model_v0.1.json")=="d2a778aea40bbe5eb3143d55284d21c8c59986a0" and git_blob("sdk_manifest/subscription_family_model_v0.1.schema.json")=="db85726b5acd3e7954746b7e59b44dbb590c83ac" and git_blob("tools/validate_subscription_family_model_v0_1.py")=="3a53a4b07cf6967bbb2dfbaf3aebb652631df969", "exact extended ordinary family model bytes")
    require(git_blob(TSD21)=="71a9cc60cd790b2de573f28ae2bb8f1dac367ef5" and git_blob(TSD21_SCHEMA)=="11ac9472132bd02385ffb509469321bc435a93a6" and git_blob(TSD21_VALIDATOR)=="76bb50d344160e6b530baf8b3289a8138c8afabc", "accepted TSD V2.1 manifest/schema and corrected documentary-ID validator bytes")
    require(git_blob(TVS22)=="951e6bdfd53c61d9fbd7c626cde95dcc26e5c34e" and git_blob(TVS22_SCHEMA)=="f08306010399e1cf7e99cb9640c3c7bfd6babb0d" and git_blob(TVS22_VALIDATOR)=="a0380ec4659a704af47aa4bff72ce7bd836bb88a","accepted TVS V2.2 staging bytes unchanged")
    require(git_blob(TVS21)=="264150735bfd0fa4c901214471ee430359ed1636" and git_blob(TVS21_SCHEMA)=="2e4979e205f255bde3a5219754ada8c0f09daee3" and git_blob(TVS21_VALIDATOR)=="e6953e6295898952f9f2809aa111f004d4940cbb","accepted TVS V2.1 staging bytes unchanged")
    require(git_blob(TKT10)=="8135335d4b91373e1830aa154d6d1c8804d669de" and git_blob(TKT10_SCHEMA)=="797caae112fac211f31515892a981d969f32b7af" and git_blob(TKT10_VALIDATOR)=="5acbf49cc4e304b3c2ec87ec32a3373b425ed330","accepted TKT V1.0 staging bytes unchanged")
    require(git_blob(NLS10)=="1a1778f1c698650f87357e269276b007d38440f6" and git_blob(NLS10_SCHEMA)=="9cd752f5d5aaa919d26b520a5699b238d611700d" and git_blob(NLS10_VALIDATOR)=="373b04fe1948fc0040e2952016f1969fe950196e","accepted NLS V1.0 staging bytes unchanged")
    require(git_blob(GNSS10)=="ee8e422dc36b44ebb7ff99079e16586c159190a1" and git_blob(GNSS10_SCHEMA)=="c4a5b33df9a91c1d119cacce3b095a85310ba980" and git_blob(GNSS10_VALIDATOR)=="1591e4574d13c50a633dc7ebe539c3a49c139770","accepted GNSS V1.0 staging bytes unchanged")
    require(git_blob(DLS10)=="fd8fa07ee873bb7e7443221531b9fda07321207e" and git_blob(DLS10_SCHEMA)=="a3a90248c732db5ade5c3c624a076c7e0e5c86ac" and git_blob(DLS10_VALIDATOR)=="9d294e22cfca924bf016df9c5dd9d07d6df4adb1","accepted DLS V1.0 staging bytes unchanged")
    require(git_blob(BLS10)=="6aeb037ee37ceb9aea4a785a48c9390bf5ef7cbf" and git_blob(BLS10_SCHEMA)=="e85e1b09028e3a88ffd06a66dc42af950d406080" and git_blob(BLS10_VALIDATOR)=="2aaf9c5333cf6ebcddee35e72f80634f8f42da19","accepted BLS V1.0 staging bytes unchanged")
    require(git_blob(CIS24)=="4130255431b8e68b974f2b546463055ad6e9ba66" and git_blob(CIS24_SCHEMA)=="ca78448dd1dcbea9f58308a98031a2ad6ecc4aed" and git_blob(CIS24_VALIDATOR)=="c72bb3f4526085353e145d012a1a6b41dd088e2a","CIS V2.4 baseline bytes unchanged")
    require(git_blob(JIS10)=="a84ab74ca04f2de0c1dfe5fbda614945b2bd286b" and git_blob(JIS10_SCHEMA)=="14920a87b05dcde6451c53040c90ba877120d8ce" and git_blob(JIS10_VALIDATOR)=="5f11efbe5d22c752f9f7960ff97acf663905dbdb","accepted JIS V1.0 staging bytes unchanged")
    require(git_blob(CIS23)=="458976bf7b3b3c426d5ef6dca2eef0170bafbe78" and git_blob(CIS23_SCHEMA)=="6dfb3d9b4659783c721b397c7f74a7502e0eda16" and git_blob(CIS23_VALIDATOR)=="deda42c68bf54f2c2c5b31e173530f7a7f81b108", "CIS V2.3 baseline bytes unchanged")
    require(git_blob(CIS22)=="6ca1a1aa4aa02ab03829ba9c107f7704104bbeae" and git_blob(CIS22_SCHEMA)=="94ef4ca8e84e3401d519628de4e8f395e1c58687" and git_blob(CIS22_VALIDATOR)=="a30f488abedc452fe4d147520297e5f8afc33b3c","CIS V2.2 baseline bytes unchanged")
    require(git_blob(CIS20)=="a244f8b3fbacd06cb28e96295b2e12dffc6fc809" and git_blob(CIS20_SCHEMA)=="6bf8b05b9a942d85ecfd6b77840d7ba315f593e3" and git_blob(CIS20_VALIDATOR)=="089874bff96350e08c2a41f9e862c1e124a3124a","CIS V2.0 baseline bytes unchanged")
    require(git_blob(CIS10)=="48e25826029015c6b592aedf33545dbfc658b872" and git_blob(CIS10_SCHEMA)=="4ff08827699f9188b0bcdc8e4eb4364e4118c7da" and git_blob(CIS10_VALIDATOR)=="ae811afc5e802788986edd270d402b52cc099eaa","CIS V1.0 baseline bytes unchanged")
    require(git_blob(SDS20)=="5fb811a9c7fda8476e47ae7466cd4fd1d7c8eacc" and git_blob(SDS20_SCHEMA)=="016f9fc7ef8fc4a631a055428a6c8a6d058a0e34" and git_blob(SDS20_VALIDATOR)=="e48dfb8ed990b222d8b917c139af544ec0d849ee","SDS V2.0 baseline bytes unchanged")
    require(git_blob(SDS10)=="f741254c5b8812665cd1db010b45a81d41da03c4" and git_blob(SDS10_SCHEMA)=="c757cd079f1a6d6f2d7824bd097e5aa54db97a98" and git_blob(SDS10_VALIDATOR)=="e8bf232e78dc5d32f249aa41f3e7b6b9b94d7370","SDS V1.0 baseline bytes unchanged")
    require(git_blob(SYSMGMT)=="efe98fa0c63c6420b5c77e2e2ac0638cd5222bf4" and git_blob(SYSMGMT_SCHEMA)=="e6aef78133debd8d82d576c1db5a95901390e60a" and git_blob(SYSMGMT_VALIDATOR)=="7db999958201c20cbef6f6320f2b78d5af8b92c9", "SystemManagement V1.0 baseline bytes unchanged")
    require(git_blob(PCS10)=="413eba73290199eccac30b12457a610203448d9f" and git_blob(PCS10_SCHEMA)=="f0fbaad0161cf6fd68aefac034503f92c138471b" and git_blob(PCS10_VALIDATOR)=="5e062c23ffc6d076ef8c0fcff7c8dce89e30820d", "PCS V1.0 baseline bytes unchanged")
    require(git_blob(PCS) == "07c71f26f5f3734bf3c51ede1381387db26c2316" and git_blob(PCS_SCHEMA) == "600e55e9f710ae0987dce553276f626907ed232a" and git_blob(PCS_VALIDATOR) == "5bcbf1efe403226915218265b39ec4a3978a5023", "PCS V2.1 baseline bytes unchanged")
    require(git_blob(DOOR) == "6b4eabbc63b731c788c7af33522e4d8992c6cd98" and git_blob(DOOR_SCHEMA) == "3e1385fd23fb90b9cada7fd941323f477a441b92", "Door baseline bytes unchanged")
    require(git_blob(SMS) == "90a86a55fff8ec9408b3e5ac6ab4c63622892b60" and git_blob(SMS_SCHEMA) == "76b1cf315e8cee73cb9d3e1e8102420c48bae77f", "SMS baseline bytes unchanged")
    data = {DMS:dms,SMS:sms,DOOR:door,PCS:pcs,PCS10:pcs10,SYSMGMT:sysmgmt,SDS10:sds10,SDS20:sds20,CIS10:cis10,CIS20:cis20,CIS22:cis22,CIS23:cis23,CIS24:cis24,JIS10:jis10,BLS10:bls10,DLS10:dls10,GNSS10:gnss10,NLS10:nls10,TKT10:tkt10,TVS21:tvs21,TVS22:tvs22,TSD21:tsd21,TSD22:tsd22,TSI21:tsi21,TSI22:tsi22,TSM21:tsm21,TSM22:tsm22,VDS20:vds20,VLS20:vls20,VRS20:vrs20,VRS24:vrs24,ARA24:ara24}
    require([m["manifest"] for m in cat["modules"]] == list(DISPATCH), "only exact registered specializations")
    profile_ids = set()
    all_profiles = []
    for module in cat["modules"]:
        service = module["service"]
        key = module["manifest"]
        require((service,module["schema"],module["validator"]) == DISPATCH[key], "exact dispatch paths and service")
        profiles = data[key]["profiles"]
        require(module["profile_ids"] == [p["profile_id"] for p in profiles], "module profile index exact")
        for p in profiles:
            require(p["service"] == service and p["profile_id"] not in profile_ids, "unique service/profile identity")
            profile_ids.add(p["profile_id"])
            keys = [(o["operation"],o["interaction_role"]) for o in p["operations"]]
            require(len(keys) == len(set(keys)), "unique operation and role within exact profile")
            require(all(o["automatic_probe_allowed"] is False for o in p["operations"]), "no automated probes")
        all_profiles.extend(profiles)
    require(cat["counts"] == rows_counts(all_profiles), "aggregate counts from all actual rows")
    verify_family_partition(cat, all_profiles, tsd21, tsd22)


def verify_family_partition(cat, profiles, tsd21, tsd22):
    """Cover every profile exactly once; ordinary Get rules remain unchanged.

    Each special snapshot is independently validated and pinned above.
    """
    expected = []
    for data, manifest, schema, validator in (
        (tsd21,TSD21,TSD21_SCHEMA,TSD21_VALIDATOR),
        (tsd22,TSD22,TSD22_SCHEMA,TSD22_VALIDATOR),
    ):
        p=data["profiles"][0]
        special=p["parameterized_family_model"]
        expected.append({"manifest":manifest,"schema":schema,"validator":validator,
                         "profile_id":p["profile_id"],"model_field":"parameterized_family_model",
                         "families":len(special["families"]),
                         "semantics":"separate_parameterized_retrieve_model_not_ordinary_get_closure"})
        names=[name for f in special["families"] for name in f["operations"].values()]
        require(len(names)==len(set(names))==6 and set(names)=={o["operation"] for o in p["operations"]},
                "complete parameterized operation coverage within exact profile")
        require(len(special["families"])==2 and special["ordinary_get_clauses_apply"] is False
                and special["universal_all_three_equality"] is False,"no ordinary closure transfer")
    require(cat["parameterized_family_models"]==expected,"exact separate family pointers/counts")
    ordinary=load(cat["subscription_family_model"]["manifest"])
    ordinary_ids=[x["profile_id"] for x in ordinary["profiles"]]
    special_ids=[x["profile_id"] for x in expected]
    require(len(ordinary_ids)==len(set(ordinary_ids))==35 and len(special_ids)==len(set(special_ids))==2
            and not set(ordinary_ids)&set(special_ids),"no overlap or duplicate between family models")
    catalog_ids=[x["profile_id"] for x in profiles]
    require(ordinary_ids==[x for x in catalog_ids if x not in special_ids] and special_ids==[x for x in catalog_ids if x not in ordinary_ids],
            "every catalog profile assigned to exactly one family model in stable lane order")
    require(sum(x["families"] for x in expected)==4,"four profile-specific parameterized families")


def verify_pointers(cat, dms):
    state = load("00_START_HERE/CURRENT_STATE.json")
    sdk = load("sdk_manifest/manifest_v0.1.json")
    for x in (state["audit"],state["sdk"]):
        require(x["service_operation_obligation_manifest"] == CATALOG and x["service_operation_obligation_schema"] == CAT_SCHEMA and x["service_operation_obligation_validator"] == VALIDATOR, "canonical catalog pointer")
        require(x["service_operation_obligation_counts"] == cat["counts"], "canonical aggregate counts")
        require(x["dms_pilot_obligation_manifest"] == DMS and x["dms_pilot_obligation_counts"] == dms["counts"], "scoped DMS regression pointer")
        require(x["parameterized_family_models"] == cat["parameterized_family_models"], "state special family pointers")
    require(sdk["source_documents"]["service_operation_obligations"] == CATALOG and sdk["source_documents"]["service_operation_obligation_schema"] == CAT_SCHEMA, "SDK canonical catalog pointer")
    require(sdk["source_documents"]["dms_pilot_operation_obligations"] == DMS, "SDK DMS module pointer")
    require(sdk["operation_model"]["obligation_catalog_counts"] == cat["counts"] and sdk["operation_model"]["obligation_pilot_counts"] == dms["counts"], "SDK scoped and aggregate counts")
    require(sdk["operation_model"]["parameterized_family_models"] == cat["parameterized_family_models"], "SDK special family pointers")


def test_sms_conditions(sms):
    """Test only: independently enumerate abstract Boolean evidence, not provider evidence ingestion."""
    partial = nulls = malformed = nonmatching = groups = 0
    p = sms["profiles"][0]
    for row in p["operations"]:
        expr = row["condition"]
        leaves = expr["any"] if "any" in expr else [expr]
        keys = [x["fact"] for x in leaves]
        for values in product((None,False,True),repeat=len(keys)):
            expected = True if True in values else None if None in values else False
            facts = {key:value for key,value in zip(keys,values) if value is not None}
            require(condition_truth(expr,facts) is expected, "partial SMS peer condition")
            partial += 1
            require(condition_truth(expr,dict(zip(keys,values))) is expected, "null SMS peer condition")
            nulls += 1
            for key,value in zip(keys,values):
                if value is None:
                    for invalid in (0,1,"true","false"):
                        require(condition_truth(expr,{**facts,key:invalid}) is expected, "invalid type cannot trigger")
                        malformed += 1
        for wrong in ("other_provider.same_profile.confirmed_support.",
                      "same_provider.other_profile.confirmed_support.",
                      "same_provider.other_service.confirmed_support.",
                      "same_provider.same_profile.inferred_support."):
            require(condition_truth(expr,{wrong+key.rsplit(".",1)[-1]:True for key in keys}) is None, "nonmatching abstract scope cannot trigger")
            nonmatching += 1
        if row["operation_kind"] != "query":
            require(condition_truth(expr,{"same_provider.same_profile.confirmed_support.Get"+row["data_family"]:True}) is None, "Get-only does not prove individual duty")
    for rule in p["normative_scope_review"]["group_support_rules"]:
        trigger,expr = rule["trigger"],rule["required_any"]
        for g,a,b in product((None,False,True),repeat=3):
            values = [g,a,b]
            keys = [trigger["fact"]]+[x["fact"] for x in expr["any"]]
            facts = {key:value for key,value in zip(keys,values) if value is not None}
            want = True if a is True or b is True else False if a is False and b is False else None
            require(condition_truth(trigger,facts) is g and condition_truth(expr,facts) is want, "Get disjunctive family rule")
            groups += 1
    require((partial,nulls,malformed,nonmatching,groups)==(30,30,64,24,54), "exact SMS condition coverage")
    print("PASSED: SMS conditions 30 partial / 30 null / 64 malformed / 24 wrong-key / 54 group combinations; 4 Get-only individual nontrigger checks; test-only")


def main():
    cat,dms,sms,door,pcs,pcs10,sysmgmt,sds10,sds20,cis10,cis20,cis22,cis23,cis24,jis10,bls10,dls10,gnss10,nls10,tkt10,tvs21,tvs22,tsd21,tsd22,tsi21,tsi22,tsm21,tsm22,vds20,vls20,vrs20,vrs24,ara24 = load(CATALOG),load(DMS),load(SMS),load(DOOR),load(PCS),load(PCS10),load(SYSMGMT),load(SDS10),load(SDS20),load(CIS10),load(CIS20),load(CIS22),load(CIS23),load(CIS24),load(JIS10),load(BLS10),load(DLS10),load(GNSS10),load(NLS10),load(TKT10),load(TVS21),load(TVS22),load(TSD21),load(TSD22),load(TSI21),load(TSI22),load(TSM21),load(TSM22),load(VDS20),load(VLS20),load(VRS20),load(VRS24),load(ARA24)
    verify_catalog(cat,dms,sms,door,pcs,pcs10,sysmgmt,sds10,sds20,cis10,cis20,cis22,cis23,cis24,jis10,bls10,dls10,gnss10,nls10,tkt10,tvs21,tvs22,tsd21,tsd22,tsi21,tsi22,tsm21,tsm22,vds20,vls20,vrs20,vrs24,ara24)
    verify_pointers(cat,dms)
    test_sms_conditions(sms)
    validate_subscription_family_model(cat,dms,sms,door,pcs,pcs10,sysmgmt,sds10,sds20,cis10,cis20,cis22,cis23,cis24,jis10,bls10,dls10,gnss10,nls10,tkt10,tvs21,tvs22,tsi21,tsi22,tsm21,tsm22,vds20,vls20,vrs20,vrs24,ara24,condition_truth)
    test_door_negative_controls(door)
    test_pcs_negative_controls(pcs)
    test_pcs10_negative_controls(pcs10)
    test_sysmgmt_negative_controls(sysmgmt)
    test_sds10_conditions(sds10)
    test_sds10_negative_controls(sds10)
    test_sds20_conditions(sds20)
    test_sds20_negative_controls(sds20)
    test_cis10_negative_controls(cis10)
    test_cis20_negative_controls(cis20)
    test_cis22_negative_controls(cis22)
    test_cis23_negative_controls(cis23)
    test_cis24_negative_controls(cis24)
    test_jis10_negative_controls(jis10)
    test_bls10_negative_controls(bls10)
    test_bls10_instances()
    test_dls10_negative_controls(dls10)
    test_dls10_instances()
    test_gnss10_negative_controls(gnss10)
    test_gnss10_instances()
    test_nls10_negative_controls(nls10)
    test_nls10_instances()
    test_tkt10_negative_controls(tkt10)
    test_tvs21_negative_controls(tvs21)
    test_tvs22_negative_controls(tvs22)
    test_tvs22_xml_controls()
    n, x, f = test_tsd21_negative_controls(tsd21), test_tsd21_xml_controls(), test_tsd21_scoped_controls()
    require((n,x,f)==(31,38,20), "exact TSD control coverage")
    print(f"PASSED: TSD V2.1 catalog controls: {n} negative controls / {x} XML controls / {f} scoped fixtures; 2 special families")
    n, x, f = test_tsd22_negative_controls(tsd22), test_tsd22_xml_controls(), test_tsd22_scoped_controls()
    require((n,x,f)==(34,85,92), "exact TSD V2.2 control coverage")
    print(f"PASSED: TSD V2.2 catalog controls: {n} negative controls / {x} XML controls / {f} scoped fixtures; 2 special families")
    n = test_tsi21_negative_controls(tsi21)
    v, i = test_tsi21_xml()
    require((n,v,i)==(37,14,32), "exact TSI V2.1 control coverage")
    print(f"PASSED: TSI V2.1 catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls")
    n = test_tsi22_negative_controls(tsi22)
    v, i = test_tsi22_xml()
    scope = test_tsi22_report_scope()
    require((n,v,i,scope)==(42,25,42,11), "exact TSI V2.2 control coverage")
    print(f"PASSED: TSI V2.2 catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls / {scope} report scope controls")
    n = test_tsm21_negative_controls(tsm21)
    v, i = test_tsm21_xml()
    scope = test_tsm21_conditions(tsm21)
    require((n,v,i,scope)==(37,20,45,580), "exact TSM V2.1 control coverage")
    print(f"PASSED: TSM V2.1 catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls / {scope} scoped condition fixtures")
    n = test_tsm22_negative_controls(tsm22)
    v, i = test_tsm22_xml()
    scope = test_tsm22_conditions(tsm22)
    reports = test_tsm22_report_scope()
    require((n,v,i,scope,reports)==(42,27,42,580,13), "exact TSM V2.2 control coverage")
    print(f"PASSED: TSM V2.2 catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls / {scope} scoped condition fixtures / {reports} report scope controls")
    n = test_vds20_negative_controls(vds20)
    v, i = test_vds20_xml()
    require((n,v,i)==(32,38,81), "exact VDS V2.0 control coverage")
    print(f"PASSED: VDS V2.0 catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls")
    n = test_vls20_negative_controls(vls20)
    v, i = test_vls20_xml()
    require((n,v,i)==(30,50,253), "exact VLS V2.0 control coverage")
    print(f"PASSED: VLS V2.0 catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls")
    n = test_vrs20_negative_controls(vrs20)
    v, i = test_vrs20_xml()
    require((n,v,i)==(38,140,196), "exact VRS V2.0 control coverage")
    print(f"PASSED: VRS V2.0 catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls")
    n = test_vrs24_negative_controls(vrs24)
    v, i = test_vrs24_xml()
    require((n,v,i)==(46,236,240), "exact VRS V2.4 candidate control coverage")
    print(f"PASSED: VRS V2.4 candidate catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls")
    n = test_ara24_negative_controls(ara24)
    v, i = test_ara24_xml()
    dv, di = test_dms_route_xml()
    require((n,v,i,dv,di)==(30,22,41,8,8), "exact ARA candidate and separate DMS control coverage")
    print(f"PASSED: ARA V2.4 candidate catalog controls: {n} negative controls / {v} valid / {i} invalid XML controls; separate DMS {dv}/{di}; no probes")
    controls = [
        ("ARA missing module", lambda a,m: a["modules"].pop(31)),
        ("ARA redirected", lambda a,m: a["modules"][31].update(manifest=VRS24)),
        ("ARA swapped profile", lambda a,m: a["modules"][31].update(profile_ids=a["modules"][30]["profile_ids"])),
        ("ARA wrong validator", lambda a,m: a["modules"][31].update(validator=VRS24_VALIDATOR)),
        ("ARA missing operation credit", lambda a,m: a["counts"].update(operations_recorded=466)),
        ("ARA missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=423)),
        ("ARA invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=170,obligations_unresolved=297)),
        ("VRS24 missing module", lambda a,m: a["modules"].pop(30)),
        ("VRS24 redirected", lambda a,m: a["modules"][30].update(manifest=VRS20)),
        ("VRS24 swapped official profile", lambda a,m: a["modules"][30].update(profile_ids=a["modules"][29]["profile_ids"])),
        ("VRS24 wrong validator", lambda a,m: a["modules"][30].update(validator=VRS20_VALIDATOR)),
        ("VRS24 missing operation credit", lambda a,m: a["counts"].update(operations_recorded=458)),
        ("VRS24 missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=415)),
        ("VRS24 invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=170,obligations_unresolved=296)),
        ("VRS missing module", lambda a,m: a["modules"].pop(29)),
        ("VRS redirected", lambda a,m: a["modules"][29].update(manifest=VLS20)),
        ("VRS swapped profile", lambda a,m: a["modules"][29].update(profile_ids=a["modules"][28]["profile_ids"])),
        ("VRS missing operation credit", lambda a,m: a["counts"].update(operations_recorded=450)),
        ("VRS missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=407)),
        ("VRS invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=170,obligations_unresolved=288)),
        ("VLS missing module", lambda a,m: a["modules"].pop(28)),
        ("VLS redirected", lambda a,m: a["modules"][28].update(manifest=VDS20)),
        ("VLS swapped profile", lambda a,m: a["modules"][28].update(profile_ids=a["modules"][27]["profile_ids"])),
        ("VLS missing operation credit", lambda a,m: a["counts"].update(operations_recorded=449)),
        ("VLS missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=406)),
        ("VLS invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=170,obligations_unresolved=280)),
        ("VDS missing module", lambda a,m: a["modules"].pop(27)),
        ("VDS redirected", lambda a,m: a["modules"][27].update(manifest=TSM22)),
        ("VDS swapped profile", lambda a,m: a["modules"][27].update(profile_ids=a["modules"][26]["profile_ids"])),
        ("VDS missing operation credit", lambda a,m: a["counts"].update(operations_recorded=443)),
        ("VDS missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=400)),
        ("VDS invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=170,obligations_unresolved=279)),
        ("TSM22 missing module", lambda a,m: a["modules"].pop(26)),
        ("TSM22 redirected", lambda a,m: a["modules"][26].update(manifest=TSM21)),
        ("TSM22 swapped profile", lambda a,m: a["modules"][26].update(profile_ids=a["modules"][25]["profile_ids"])),
        ("TSM22 missing operation credit", lambda a,m: a["counts"].update(operations_recorded=438)),
        ("TSM22 missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=395)),
        ("TSM22 lost conditional duty", lambda a,m: a["counts"].update(obligations_terminal=166,obligations_unresolved=277)),
        ("TSM21 missing module", lambda a,m: a["modules"].pop(25)),
        ("TSM21 redirected", lambda a,m: a["modules"][25].update(manifest=TSI22)),
        ("TSM21 swapped profile", lambda a,m: a["modules"][25].update(profile_ids=a["modules"][24]["profile_ids"])),
        ("TSM21 missing operation credit", lambda a,m: a["counts"].update(operations_recorded=433)),
        ("TSM21 missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=390)),
        ("TSM21 lost conditional duty", lambda a,m: a["counts"].update(obligations_terminal=163,obligations_unresolved=275)),
        ("TSI22 missing module", lambda a,m: a["modules"].pop(24)),
        ("TSI22 redirected", lambda a,m: a["modules"][24].update(manifest=TSI21)),
        ("TSI22 swapped profile", lambda a,m: a["modules"][24].update(profile_ids=a["modules"][23]["profile_ids"])),
        ("TSI22 missing operation credit", lambda a,m: a["counts"].update(operations_recorded=430,obligations_unresolved=267)),
        ("TSI22 missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=387)),
        ("TSI22 invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=166,obligations_unresolved=267)),
        ("TSI21 missing module", lambda a,m: a["modules"].pop(23)),
        ("TSI21 redirected", lambda a,m: a["modules"][23].update(manifest=TSD22)),
        ("TSI21 swapped profile", lambda a,m: a["modules"][23].update(profile_ids=a["modules"][22]["profile_ids"])),
        ("TSI21 missing operation credit", lambda a,m: a["counts"].update(operations_recorded=427,obligations_unresolved=264)),
        ("TSI21 missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=384)),
        ("TSI21 invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=166,obligations_unresolved=264)),
        ("TSD22 missing module", lambda a,m: a["modules"].pop(22)),
        ("TSD22 redirected", lambda a,m: a["modules"][22].update(manifest=TSD21)),
        ("TSD22 swapped profile", lambda a,m: a["modules"][22].update(profile_ids=a["modules"][21]["profile_ids"])),
        ("TSD22 missing operation credit", lambda a,m: a["counts"].update(operations_recorded=421,obligations_unresolved=258)),
        ("TSD22 missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=378)),
        ("TSD22 invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=169,obligations_unresolved=258)),
        ("TSD22 absent special pointer", lambda a,m: a["parameterized_family_models"].pop()),
        ("TSD22 duplicate special profile", lambda a,m: a["parameterized_family_models"][1].update(profile_id=a["parameterized_family_models"][0]["profile_id"])),
        ("TSD22 wrong special family count", lambda a,m: a["parameterized_family_models"][1].update(families=4)),
        ("TSD22 ordinary closure alias", lambda a,m: a["parameterized_family_models"][1].update(semantics="ordinary_get_closure")),
        ("TSD21 missing module", lambda a,m: a["modules"].pop(21)),
        ("TSD21 redirected", lambda a,m: a["modules"][21].update(manifest=TVS22)),
        ("TSD21 swapped profile", lambda a,m: a["modules"][21].update(profile_ids=a["modules"][20]["profile_ids"])),
        ("TSD21 missing operation credit", lambda a,m: a["counts"].update(operations_recorded=415,obligations_unresolved=252)),
        ("TSD21 missing review credit", lambda a,m: a["counts"].update(obligations_reviewed=372)),
        ("TSD21 invented terminal duty", lambda a,m: a["counts"].update(obligations_terminal=169,obligations_unresolved=252)),
        ("TSD21 absent special pointer", lambda a,m: a.pop("parameterized_family_models")),
        ("TSD21 wrong special profile", lambda a,m: a["parameterized_family_models"][0].update(profile_id=a["modules"][20]["profile_ids"][0])),
        ("TSD21 wrong special family count", lambda a,m: a["parameterized_family_models"][0].update(families=3)),
        ("TSD21 ordinary closure alias", lambda a,m: a["parameterized_family_models"][0].update(semantics="ordinary_get_closure")),
        ("TVS22 profile swapped", lambda a,m: a["modules"][20].update(profile_ids=a["modules"][19]["profile_ids"])),
        ("TVS22 redirected", lambda a,m: a["modules"][20].update(manifest=TVS21)),
        ("TVS22 missing module", lambda a,m: a["modules"].pop(20)),
        ("TVS22 invented terminal credit", lambda a,m: a["counts"].update(obligations_terminal=176,obligations_unresolved=239)),
        ("TVS22 missing normative review credit", lambda a,m: a["counts"].update(obligations_reviewed=359)),
        ("TVS22 missing operation credit", lambda a,m: a["counts"].update(operations_recorded=402,obligations_unresolved=239)),
        ("TVS profile swapped", lambda a,m: a["modules"][19].update(profile_ids=a["modules"][18]["profile_ids"])),
        ("TVS redirected", lambda a,m: a["modules"][19].update(manifest=TKT10)),
        ("TVS missing module", lambda a,m: a["modules"].pop(19)),
        ("TVS invented terminal credit", lambda a,m: a["counts"].update(obligations_terminal=176,obligations_unresolved=226)),
        ("TVS missing normative review credit", lambda a,m: a["counts"].update(obligations_reviewed=346)),
        ("TVS missing operation credit", lambda a,m: a["counts"].update(operations_recorded=389,obligations_unresolved=226)),
        ("TKT profile swapped", lambda a,m: a["modules"][18].update(profile_ids=a["modules"][17]["profile_ids"])),
        ("TKT redirected", lambda a,m: a["modules"][18].update(manifest=NLS10)),
        ("TKT missing module", lambda a,m: a["modules"].pop(18)),
        ("TKT invented terminal credit", lambda a,m: a["counts"].update(obligations_terminal=172,obligations_unresolved=217)),
        ("TKT missing normative review credit", lambda a,m: a["counts"].update(obligations_reviewed=337)),
        ("TKT missing operation credit", lambda a,m: a["counts"].update(operations_recorded=380,obligations_unresolved=217)),
        ("NLS profile swapped", lambda a,m: a["modules"][17].update(profile_ids=a["modules"][16]["profile_ids"])),
        ("NLS redirected", lambda a,m: a["modules"][17].update(manifest=GNSS10)),
        ("NLS missing module", lambda a,m: a["modules"].pop(17)),
        ("NLS fabricated addressed operation", lambda a,m: a["counts"].update(operations_recorded=390,obligations_unresolved=227)),
        ("NLS fabricated normative operation credit", lambda a,m: a["counts"].update(obligations_reviewed=347)),
        ("NLS inventory not counted", lambda a,m: a["counts"].update(inventories_verified=22)),
        ("GNSS profile swapped", lambda a,m: a["modules"][16].update(profile_ids=a["modules"][15]["profile_ids"])),
        ("GNSS redirected", lambda a,m: a["modules"][16].update(manifest=DLS10)),
        ("GNSS missing module", lambda a,m: a["modules"].pop(16)),
        ("GNSS fabricated addressed operation", lambda a,m: a["counts"].update(operations_recorded=390,obligations_unresolved=227)),
        ("GNSS fabricated normative operation credit", lambda a,m: a["counts"].update(obligations_reviewed=347)),
        ("GNSS inventory not counted", lambda a,m: a["counts"].update(inventories_verified=21)),
        ("DLS profile swapped", lambda a,m: a["modules"][15].update(profile_ids=a["modules"][14]["profile_ids"])),
        ("DLS redirected", lambda a,m: a["modules"][15].update(manifest=BLS10)),
        ("DLS missing module", lambda a,m: a["modules"].pop(15)),
        ("DLS fabricated addressed operation", lambda a,m: a["counts"].update(operations_recorded=390,obligations_unresolved=227)),
        ("DLS fabricated normative operation credit", lambda a,m: a["counts"].update(obligations_reviewed=347)),
        ("DLS inventory not counted", lambda a,m: a["counts"].update(inventories_verified=20)),
        ("BLS profile swapped", lambda a,m: a["modules"][14].update(profile_ids=a["modules"][13]["profile_ids"])),
        ("BLS redirected", lambda a,m: a["modules"][14].update(manifest=JIS10)),
        ("BLS missing module", lambda a,m: a["modules"].pop(14)),
        ("BLS invented terminal credit", lambda a,m: a["counts"].update(obligations_terminal=166,obligations_unresolved=214)),
        ("JIS profile swapped", lambda a,m: a["modules"][13].update(profile_ids=a["modules"][12]["profile_ids"])),
        ("JIS redirected", lambda a,m: a["modules"][13].update(manifest=CIS24)),
        ("JIS missing module", lambda a,m: a["modules"].pop(13)),
        ("JIS invented terminal credit", lambda a,m: a["counts"].update(obligations_terminal=190,obligations_unresolved=190)),
        ("CIS V2.4 profile promoted", lambda a,m: a["modules"][12].update(profile_ids=["xsd:CustomerInformationService@2.4:official"])),
        ("CIS V2.4 redirected", lambda a,m: a["modules"][12].update(manifest=CIS23)),
        ("CIS V2.4 hypotheses counted", lambda a,m: a["counts"].update(operations_recorded=396)),
        ("CIS V2.4 normative credit invented", lambda a,m: a["counts"].update(obligations_reviewed=a["counts"]["obligations_reviewed"]+9)),
        ("CIS V2.3 profile swapped", lambda a,m: a["modules"][11].update(profile_ids=a["modules"][10]["profile_ids"])),
        ("CIS V2.3 redirected", lambda a,m: a["modules"][11].update(manifest=CIS22)),
        ("CIS V2.2 profile swapped", lambda a,m: a["modules"][10].update(profile_ids=a["modules"][9]["profile_ids"])),
        ("CIS V2.2 redirected", lambda a,m: a["modules"][10].update(manifest=CIS20)),
        ("CIS V2.0 profile swapped", lambda a,m: a["modules"][9].update(profile_ids=a["modules"][8]["profile_ids"])),
        ("CIS V2.0 redirected", lambda a,m: a["modules"][9].update(manifest=CIS10)),
        ("CIS V1.0 profile swapped", lambda a,m: a["modules"][8].update(profile_ids=a["modules"][7]["profile_ids"])),
        ("CIS V1.0 redirected", lambda a,m: a["modules"][8].update(manifest=SDS20)),
        ("SDS V2.0 profile swapped", lambda a,m: a["modules"][7].update(profile_ids=a["modules"][6]["profile_ids"])),
        ("SDS V2.0 redirected", lambda a,m: a["modules"][7].update(manifest=SDS10)),
        ("PCS profile swapped", lambda a,m: a["modules"][4].update(profile_ids=a["modules"][3]["profile_ids"])),
        ("PCS module redirected", lambda a,m: a["modules"][4].update(manifest=PCS)),
        ("SystemManagement profile swapped", lambda a,m: a["modules"][5].update(profile_ids=a["modules"][1]["profile_ids"])),
        ("SystemManagement redirected to successor", lambda a,m: a["modules"][5].update(manifest=SMS)),
        ("SDS profile swapped", lambda a,m: a["modules"][6].update(profile_ids=a["modules"][5]["profile_ids"])),
        ("SDS redirected", lambda a,m: a["modules"][6].update(manifest=SYSMGMT)),
        ("unknown service", lambda a,m: a["modules"][1].update(service="UnknownService")),
        ("duplicate module", lambda a,m: a["modules"].append(copy.deepcopy(a["modules"][0]))),
        ("redirected module", lambda a,m: a["modules"][1].update(manifest=DMS)),
        ("profile index alias", lambda a,m: a["modules"][1]["profile_ids"].append("xsd:SMS@2.3:official")),
        ("aggregate drift", lambda a,m: a["counts"].update(operations_recorded=194)),
        ("unsafe release", lambda a,m: a["policy"].update(manufacturer_release_ready=True)),
        ("minimum SMS presence", lambda a,m: m["profiles"][0]["service_presence"].update(minimum_instances=1)),
        ("wrong dependency", lambda a,m: m["profiles"][0]["dependency_closure"].update({CX:"0"*40})),
        ("wrong PDF pin", lambda a,m: m["profiles"][0]["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("missing operation", lambda a,m: m["profiles"][0]["operations"].pop()),
        ("SystemStatus alias", lambda a,m: m["profiles"][0]["operations"][3].update(operation="GetSystemStatus")),
        ("invented Get request", lambda a,m: m["profiles"][0]["operations"][0].update(request_schema_ref={"filename":SX,"root":"GetDeviceStatusRequest","type":"GetDeviceStatusRequestStructure"})),
        ("invented qualified Subscribe root", lambda a,m: m["profiles"][0]["operations"][1]["request_schema_ref"].update(root="SystemMonitoringService.SubscribeDeviceStatusRequest")),
        ("swapped response family", lambda a,m: m["profiles"][0]["operations"][0].update(immediate_response_schema_ref=copy.deepcopy(m["profiles"][0]["operations"][3]["immediate_response_schema_ref"]))),
        ("wrong HTTP method", lambda a,m: m["profiles"][0]["operations"][1].update(transport_method="GET")),
        ("unproven unconditional duty", lambda a,m: m["profiles"][0]["operations"][0].update(obligation="MANDATORY")),
        ("inferred callback XML ACK", lambda a,m: m["profiles"][0]["operations"][1]["callback_context"].update(xml_ack_requirement="MANDATORY")),
        ("invented callback root", lambda a,m: m["profiles"][0]["operations"][1]["callback_context"].update(payload_schema_ref={"filename":CX,"root":"DataAcceptedResponse","type":"DataAcceptedResponseStructure"})),
        ("unsafe probe", lambda a,m: m["profiles"][0]["operations"][1].update(automatic_probe_allowed=True)),
        ("incorrect generic compositor", lambda a,m: m["profiles"][0]["operations"][2]["response_context"].update(compositor="choice")),
        ("Get alone individual trigger", lambda a,m: m["profiles"][0]["operations"][1].update(condition={"fact":"same_provider.same_profile.confirmed_support.GetDeviceStatus","equals":True})),
        ("cross-family peer", lambda a,m: m["profiles"][0]["operations"][0]["condition"]["any"][0].update(fact="same_provider.same_profile.confirmed_support.SubscribeServiceStatus")),
        ("self peer", lambda a,m: m["profiles"][0]["operations"][1]["condition"].update(fact="same_provider.same_profile.confirmed_support.SubscribeDeviceStatus")),
        ("wrong evidence scope", lambda a,m: m["profiles"][0]["operations"][2]["condition"].update(fact="other_provider.same_profile.confirmed_support.SubscribeDeviceStatus")),
        ("invented group conjunction", lambda a,m: m["profiles"][0]["normative_scope_review"]["group_support_rules"][0].update(required_any={"all":[]})),
        ("waived independent baseline", lambda a,m: m["profiles"][0]["normative_scope_review"].update(independent_family_baseline="OPTIONAL")),
        ("unproven callback HTTP ACK", lambda a,m: m["profiles"][0]["operations"][1]["callback_context"].update(http_ack_requirement="MANDATORY")),
    ]
    require(len(controls)==167, "exact catalog negative control inventory")
    for name, mutate in controls:
        a,m = copy.deepcopy(cat),copy.deepcopy(sms)
        mutate(a,m)
        try:
            verify_catalog(a,dms,m,door,pcs,pcs10,sysmgmt,sds10,sds20,cis10,cis20,cis22,cis23,cis24,jis10,bls10,dls10,gnss10,nls10,tkt10,tvs21,tvs22,tsd21,tsd22,tsi21,tsi22,tsm21,tsm22,vds20,vls20,vrs20,vrs24,ara24)
        except (ValueError, ValidationError):
            print("OK  negative control rejected: "+name)
        else:
            raise ValueError("negative control accepted: "+name)
    print("PASSED: canonical catalog v0.2; 37 profiles / 467 operations / 424 reviewed / 169 terminal / 298 unresolved; 6 SMS legacy conditional rows; 6 SystemManagement reviewed unresolved; SDS V1.0 and V2.0 each 1 conditional / 5 reviewed unresolved; 25 each CIS V1.0, V2.0, V2.2 and V2.3 reviewed unresolved; 9 CIS V2.4 structural authority-gap rows only; 27 JIS V1.0 reviewed unresolved; 3 BLS V1.0 reviewed unresolved; DLS, GNSS and NLS V1.0 verified UDP with zero addressed operations; 9 TKT V1.0 reviewed unresolved; 13 each TVS V2.1 and V2.2 reviewed unresolved; 6 each TSD V2.1 and V2.2 reviewed unresolved; 3 each TSI V2.1 and V2.2 reviewed unresolved; TSM V2.1 and V2.2 each 3 conditional/2 unresolved; 6 VDS V2.0 reviewed unresolved; 1 VLS V2.0 reviewed unresolved, no family; 8 VRS V2.0 reviewed unresolved; 8 VRS V2.4 candidate reviewed unresolved; 1 ARA V2.4 candidate reviewed unresolved, no family; 4 separate parameterized families; 167 negative controls; no probes")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
