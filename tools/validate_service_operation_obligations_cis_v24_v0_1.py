#!/usr/bin/env python3
"""CIS V2.4 candidate structural inventory. No endpoint or manufacturer verdict."""
from __future__ import annotations
import copy
import hashlib
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
CIS24 = "sdk_manifest/service_operation_obligations_cis_v24_v0.1.json"
CIS24_SCHEMA = "sdk_manifest/service_operation_obligations_cis_v24_v0.1.schema.json"
CIS24_VALIDATOR = "tools/validate_service_operation_obligations_cis_v24_v0_1.py"
S = "CustomerInformationService"
PID = "xsd:CustomerInformationService@2.4:candidate"
SX, CX, EX = "IBIS-IP_CustomerInformationService_V2.4.xsd", "IBIS-IP_common_V2.4.xsd", "IBIS-IP_Enumerations_V2.4.xsd"
BLOBS = {"IBIS-IP_CustomerInformationService_V2.4.xsd":"49475efc7ed708f9d11999fa72703a98f1d3ce04","IBIS-IP_common_V2.4.xsd":"1946fd37e29ced605654f49ea3d98cd2fbbdc8e4","IBIS-IP_Enumerations_V2.4.xsd":"2afed8cf23afa91db92b0f043cc5b4ad428b0f25"}
PINS = {"VDV301-2_GC_V2.4":"048f805fe3ddc894556899a94e36ec1b5d93eea31b8cdc5a88fac5ad87235e4d","COMMON_V2.4":"01c233239d6d488dd814e3c9fc2a21841913298ef25442a21ab9208c4120452a"}
NS = {"xs": "http://www.w3.org/2001/XMLSchema"}
FAMILIES = ["AllData","CurrentAnnouncement","CurrentConnectionInformation","CurrentDisplayContent","CurrentStopPoint","CurrentStopIndex","TripData","VehicleData"]
NAMES = ["Get" + f for f in FAMILIES] + ["RetrievePartialStopSequence"]
ROOTS = [S + "." + n + "Response" for n in NAMES[:-1]] + [S + ".RetrievePartialStopSequenceRequest", S + ".RetrievePartialStopSequenceResponse"]
COMMON = ["SubscribeRequest", "SubscribeResponse", "UnsubscribeRequest", "UnsubscribeResponse", "DataAcceptedResponse"]
ENUM_GLOBALS = ["RailSubmode", "CoachSubmode", "MetroSubmode", "BusSubmode", "TramSubmode", "WaterSubmode", "AirSubmode", "TelecabinSubmode", "FunicularSubmode", "TaxiSubmode", "SelfDriveSubmode"]

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def blob(path):
    raw = (ROOT / path).read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def members(root, typ, compositor):
    node = root.find(f"xs:complexType[@name='{typ}']/xs:{compositor}", NS)
    require(node is not None, "missing type/compositor " + typ)
    return [(e.get("name"), e.get("type"), e.get("minOccurs", "1"), e.get("maxOccurs", "1")) for e in node.findall("xs:element", NS)]

def m(n, t, lo="1", hi="1"):
    return n,t,lo,hi

def enum(root, name):
    return [n.get("value") for n in root.findall(f"xs:simpleType[@name='{name}']/xs:restriction/xs:enumeration", NS)]

def verify_cis24(data):
    schema = load(CIS24_SCHEMA)
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(data)
    p = data["profiles"][0]
    require((p["profile_id"],p["service"],p["service_version"],p["xsd_authority"],p["service_xsd"],p["service_xsd_blob"]) == (PID,S,"2.4","candidate",SX,BLOBS[SX]), "exact candidate identity")
    require(p["dependency_closure"] == BLOBS and all(blob(f)==h for f,h in BLOBS.items()), "exact selected closure bytes")
    authority = load("sdk_manifest/root_schema_authority_v0.1.json")["classes"]
    require(all(f in authority["candidate"] and f not in authority["official"] and f not in authority["integration"] for f in BLOBS), "candidate only")
    route = load("sdk_manifest/routing_overrides_v0.1.json")
    gates = [g for g in route["candidate_gates"] if g["service_name"]==S and g["service_version"]=="2.4"]
    require(len(gates)==1 and gates[0]["schema"]==SX and gates[0]["explicit_opt_in_required"] is True, "candidate opt-in")
    s,c,e = (ET.parse(ROOT/f).getroot() for f in (SX,CX,EX))
    require([{n.get("schemaLocation") for n in z.findall("xs:include",NS)} for z in (s,c,e)]==[{CX,EX},{EX},set()] and all(not z.findall("xs:import",NS) for z in (s,c,e)), "exact include closure")
    expected = [(n,n+"Structure") for n in ROOTS]
    require([(n.get("name"),n.get("type")) for n in s.findall("xs:element",NS)]==expected, "ten exact global roots")
    group = s.find("xs:group[@name='CustomerInformationServiceOperations']/xs:sequence",NS)
    require(group is not None and [(n.get("name"),n.get("type")) for n in group.findall("xs:element",NS)]==expected, "ten exact group members")
    require([(n.get("name"),n.get("type")) for n in c.findall("xs:element",NS)]==[(n,n+"Structure") for n in COMMON], "five generic Common roots only")
    require([(n.get("name"),n.get("type"),n.get("default")) for n in e.findall("xs:element",NS)]==[(n,n+"Enumeration","unknown") for n in ENUM_GLOBALS], "eleven Enum globals")
    require(len(s.findall("xs:complexType",NS))==19 and len(s.findall("xs:group",NS))==2, "service named declaration counts")
    for verb in ("Subscribe","Unsubscribe"):
        require(members(c,verb+"RequestStructure","sequence")==[m("Client-IP-Address","IBIS-IP.string"),m("ReplyPort","IBIS-IP.int","0"),m("ReplyPath","IBIS-IP.string","0")], "generic request fields")
    require(members(c,"SubscribeResponseStructure","sequence")==[m("Active","IBIS-IP.boolean","0"),m("Heartbeat","IBIS-IP.duration","0"),m("OperationErrorMessage","IBIS-IP.string","0")], "generic subscribe response")
    require(members(c,"UnsubscribeResponseStructure","sequence")==[m("Active","IBIS-IP.boolean"),m("OperationErrorMessage","IBIS-IP.string","0")], "CE-024 required Active")
    err=m("OperationErrorMessage","IBIS-IP.string")
    require(members(c,"DataAcceptedResponseStructure","choice")==[m("DataAcceptedResponseData","DataAcceptedResponseDataStructure"),err], "generic response choice, not callback mandate")
    require(members(c,"InternationalTextType","sequence")==[m("Value","xs:string"),m("Language","xs:language"),m("ErrorCode","ErrorCodeEnumeration","0")], "primitive text shape")
    require(members(s,S+".RetrievePartialStopSequenceRequestStructure","sequence")==[m("StartingStopIndex","IBIS-IP.int"),m("NumberOfStopPoints","IBIS-IP.int")], "Retrieve mandatory parameters")
    require(members(s,S+".RetrievePartialStopSequenceResponseStructure","choice")==[m("PartialStopSequenceData",S+".PartialStopSequenceData"),err], "Retrieve response choice")
    require(members(c,"StopSequenceStructure","sequence")==[m("StopPoint","StopInformationStructure","2","unbounded")], "StopSequence min two is not Retrieve input range")
    require(members(c,"BeaconPointStructure","sequence")[-1]==m("Description","InternationalTextType","0","unbounded"), "candidate corrected spelling")
    line=members(c,"LineInformationStructure","sequence")
    require(line[1:3]==[m("LineName","InternationalTextType","0","unbounded"),m("LineShortName","InternationalTextType","0","unbounded")] and line[-3:]==[m(n,"IBIS-IP.string","0") for n in ("LinePublicCode","LineSymbolText","ExternalLineRef")], "LineInformation shape and candidate additions")
    req=members(c,"StopInformationRequestStructure","sequence")
    for prefix in ("Arrival","Departure"):
        i=next(i for i,x in enumerate(req) if x[0]==prefix+"Scheduled")
        require(req[i+1]==m(prefix+"Expected","IBIS-IP.dateTime","0"), "candidate timing placement")
    require(next(x for x in req if x[0]=="StopName")==m("StopName","InternationalTextType","0","unbounded"), "DRCOM21-001 preserved")
    require(members(c,"StopInformationStructure","sequence")[-5:]==[m("StopShortName","InternationalTextType","0","unbounded"),m("StopLongNo","IBIS-IP.int","0"),m("PointNumber","IBIS-IP.int","0"),m("StopGlobalID","IBIS-IP.string","0"),m("StopPointGlobalID","IBIS-IP.string","0")], "five added stop fields")
    trip=members(c,"TripInformationStructure","sequence")
    require(trip[-2:]==[m("BlockNumber","IBIS-IP.int","0"),m("ExternalVehicleJourneyRef","IBIS-IP.string","0")] and [x for x in trip if x[0].startswith("AdditionalTextMessage")]==[m("AdditionalTextMessage"+suffix,"InternationalTextType","0") for suffix in [""]+[str(i) for i in range(1,10)]], "trip additions and CE-005")
    require("OperationNotSupported" in enum(e,"ErrorCodeEnumeration") and "AnalogRadioService" in enum(e,"ServiceNameEnumeration"), "lexemes not capability evidence")
    require("Wheelchair" in enum(e,"DoorCountingObjectClassEnumeration") and "WheelChair" not in enum(e,"DoorCountingObjectClassEnumeration"), "candidate case")
    require(p["document_source_ids"]==[] and p["inventory_state"]=="structural_inventory_verified" and p["service_presence"]=={"obligation":"UNRESOLVED","evidence":[]}, "documentary gap")
    sources={x["source_id"]:x for x in load("audit_registry/pdf_source_registry_v0.1.json")["sources"]}
    pins={x["source_id"]:x for x in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    require("CIS_V2.4" not in sources and "CIS_V2.4" not in pins, "registered CIS2.4 source requires fresh review")
    for sid,sha in PINS.items():
        require(sid in sources and pins[sid]["expected_sha256"]==sha, "exact supplemental source pins")
    for loc in p["documentary_authority_gap"]["version_rule"]+p["documentary_authority_gap"]["general_application_boundary"]+p["general_conventions_context"]["evidence"]:
        require(loc["source_id"] in PINS and loc["sha256"]==PINS[loc["source_id"]] and all(1<=n<=(84 if loc["source_id"].startswith("VDV") else 63) for n in loc["printed_pages"]), "bounded context locator")
    require(all((ROOT/path).is_file() for path in p["source_review_reports"]), "actual evidence reports")
    require(p["candidate_provenance"]["external_closure_byte_identity"]==BLOBS and p["candidate_provenance"]["merged"] is False, "preserved provenance boundary")
    rows=p["operations"]
    require([r["operation"] for r in rows]==NAMES, "nine structural candidates only")
    for r in rows:
        n=r["operation"]
        response=S+"."+n+"Response"
        request=S+"."+n+"Request" if n.startswith("Retrieve") else None
        roots=([request] if request else [])+[response]
        require(r["structural_types"]=={"request":request+"Structure" if request else None,"response":response+"Structure"} and r["xsd_structure"]=={"service_global_elements":roots,"service_group_members":roots,"common_types":[]}, "exact structural linkage")
        require(r["documented_inventory"]=="unverified" and r["inventory_locator"] is None and r["documented_request_type"] is None and r["documented_response_type"] is None, "no invented documentation")
        require(r["obligation"]=="UNRESOLVED" and r["review_state"]=="authority_gap_reviewed_unresolved" and r["obligation_evidence"]==[] and r["condition"] is None and r["transport_method"] is None and r["unsupported_response"] is None and r["callback_context"] is None and not r["automatic_probe_allowed"] and not r["manufacturer_fault_allowed"], "fail closed")
    hyp=p["subscription_hypotheses"]
    require(hyp["state"]=="context_only_not_counted" and [f["data_family"] for f in hyp["families"]]==FAMILIES and hyp["generic_common_globals"]==COMMON and hyp["named_subscription_operations_recorded"]==0 and hyp["documented_groups_recorded"]==0 and hyp["structural_excluded_family_count"]==8 and hyp["retrieve_is_not_subscription_family"] is True, "no synthetic groups")
    for f in hyp["families"]:
        require(f["potential_names"]==["Subscribe"+f["data_family"],"Unsubscribe"+f["data_family"]] and f["documented_inventory"]=="unverified" and f["applicability"]==f["obligation"]=="UNRESOLVED" and f["condition"] is None and not f["automatic_probe_allowed"] and not f["manufacturer_fault_allowed"], "hypothesis only")
    counts=dict(profiles=len(data["profiles"]),inventories_verified=int(p["inventory_state"]=="structural_inventory_verified"),operations_recorded=len(rows),obligations_terminal=sum(r["obligation"]!="UNRESOLVED" for r in rows),obligations_unresolved=sum(r["obligation"]=="UNRESOLVED" for r in rows),automatic_probes_allowed=sum(r["automatic_probe_allowed"] for r in rows),obligations_reviewed=sum(r["review_state"] in ("obligation_verified","obligation_reviewed_unresolved") for r in rows))
    require(counts==data["counts"], "derived counts; authority gap not normative review credit")

def test_cis24_negative_controls(data):
    p=lambda x:x["profiles"][0]
    row=lambda x:p(x)["operations"][0]
    hyp=lambda x:p(x)["subscription_hypotheses"]["families"][0]
    gap=lambda x:p(x)["documentary_authority_gap"]
    ctx=lambda x:p(x)["general_conventions_context"]
    controls=[
        ("official promotion",lambda x:p(x).update(xsd_authority="official")),
        ("integration substitution",lambda x:p(x).update(xsd_authority="integration")),
        ("wrong profile version",lambda x:p(x).update(service_version="2.3")),
        ("service blob swapped",lambda x:p(x).update(service_xsd_blob="bf921c857a3abfcbe9c6c24fe525d6cc7d2d399e")),
        ("Common substitution",lambda x:p(x)["dependency_closure"].update({CX:"0d8926c4063c12de9a5e68b6f0addaab35a55dc1"})),
        ("Enum substitution",lambda x:p(x)["dependency_closure"].update({EX:"2a23b512379b18e8f122ac1272cef8229fb86283"})),
        ("invented CIS PDF",lambda x:p(x)["document_source_ids"].append("CIS_V2.4")),
        ("inherited CIS PDF",lambda x:p(x)["document_source_ids"].append("CIS_V2.3")),
        ("promoted inventory",lambda x:p(x).update(inventory_state="inventory_verified")),
        ("service mandatory",lambda x:p(x)["service_presence"].update(obligation="MANDATORY")),
        ("fake locator",lambda x:row(x).update(inventory_locator={"source_id":"CIS_V2.4","printed_pages":[10]})),
        ("documented row",lambda x:row(x).update(documented_inventory="present")),
        ("documented response inferred",lambda x:row(x).update(documented_response_type=row(x)["structural_types"]["response"])),
        ("Get request invented",lambda x:row(x)["structural_types"].update(request="GetAllDataRequestStructure")),
        ("lost Retrieve request",lambda x:p(x)["operations"][-1]["structural_types"].update(request=None)),
        ("synthetic subscription",lambda x:p(x)["operations"].append({**row(x),"operation":"SubscribeAllData"})),
        ("duplicate row",lambda x:p(x)["operations"].append(copy.deepcopy(row(x)))),
        ("missing row",lambda x:p(x)["operations"].pop()),
        ("mandatory duty",lambda x:row(x).update(obligation="MANDATORY")),
        ("optional duty",lambda x:row(x).update(obligation="OPTIONAL")),
        ("conditional duty",lambda x:row(x).update(obligation="CONDITIONAL",condition={"fact":"confirmed_support.SubscribeAllData","equals":True})),
        ("normative credit",lambda x:row(x).update(review_state="obligation_reviewed_unresolved")),
        ("transport asserted",lambda x:row(x).update(transport_method="GET")),
        ("unsupported encoding",lambda x:row(x).update(unsupported_response="OperationNotSupported")),
        ("callback invented",lambda x:row(x).update(callback_context={"root":"DataAcceptedResponse"})),
        ("probe enabled",lambda x:row(x).update(automatic_probe_allowed=True)),
        ("manufacturer fault",lambda x:row(x).update(manufacturer_fault_allowed=True)),
        ("candidate opt-in removed",lambda x:gap(x).update(explicit_candidate_opt_in_required=False)),
        ("publication invented",lambda x:gap(x).update(cis_v24_pdf_established=True)),
        ("absolute absence claimed",lambda x:gap(x).update(absence_is_not_proof_of_universal_absence=False)),
        ("PR merged",lambda x:p(x)["candidate_provenance"].update(merged=True)),
        ("predecessor normative",lambda x:gap(x).update(predecessor_document_context_only=None)),
        ("context supports endpoints",lambda x:ctx(x).update(context_not_endpoint_support=False)),
        ("group applicable",lambda x:ctx(x).update(applicability="MANDATORY")),
        ("XML ACK mandatory",lambda x:ctx(x).update(xml_ack_requirement="MANDATORY")),
        ("HTTP ACK invented",lambda x:ctx(x).update(http_ack_requirement="200")),
        ("callback root invented",lambda x:ctx(x).update(callback_payload_root="DataAcceptedResponse")),
        ("heartbeat forced",lambda x:ctx(x).update(heartbeat_when_absent_or_zero="mandatory_monitoring")),
        ("hypothesis promoted",lambda x:hyp(x).update(documented_inventory="present")),
        ("hypothesis conditional",lambda x:hyp(x).update(obligation="CONDITIONAL")),
        ("hypothesis applicable",lambda x:hyp(x).update(applicability="MANDATORY")),
        ("hypothesis probe",lambda x:hyp(x).update(automatic_probe_allowed=True)),
        ("hypothesis fault",lambda x:hyp(x).update(manufacturer_fault_allowed=True)),
        ("fake counted group",lambda x:p(x)["subscription_hypotheses"].update(documented_groups_recorded=8)),
        ("count hypothetical names",lambda x:p(x)["subscription_hypotheses"].update(named_subscription_operations_recorded=16)),
        ("Retrieve triplet",lambda x:p(x)["subscription_hypotheses"].update(retrieve_is_not_subscription_family=False)),
        ("inflate reviewed count",lambda x:x["counts"].update(obligations_reviewed=9)),
        ("inflate operation count",lambda x:x["counts"].update(operations_recorded=25)),
    ]
    for label,mutate in controls:
        bad=copy.deepcopy(data)
        mutate(bad)
        try:
            verify_cis24(bad)
        except (ValueError,ValidationError):
            print("OK CIS V2.4 negative control rejected:",label)
        else:
            raise ValueError("negative control accepted: "+label)
    require(len(controls)==48,"exact control count")
    print("PASSED: CIS V2.4 candidate structural inventory; 9 recorded, 0 normatively reviewed, 16 context-only names, 8 excluded structural families; 48 rejected controls")

if __name__=="__main__":
    data=load(CIS24)
    verify_cis24(data)
    test_cis24_negative_controls(data)
