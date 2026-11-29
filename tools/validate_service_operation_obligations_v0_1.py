#!/usr/bin/env python3
"""Phase C pilot gate; not a probe executor, runtime matcher or manufacturer verdict engine."""
from __future__ import annotations
import copy
import hashlib
import io
import json
from contextlib import redirect_stdout
from pathlib import Path
import xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
MATRIX = "sdk_manifest/service_operation_obligations_v0.1.json"
SCHEMA = "sdk_manifest/service_operation_obligations_v0.1.schema.json"
XS = {"xs": "http://www.w3.org/2001/XMLSchema"}
SERVICE = "DeviceManagementService"
V20 = "IBIS-IP_DeviceManagementService_V2.0.xsd"
COMMON = "IBIS-IP_common_V2.0.xsd"
ENUMS = "IBIS-IP_Enumerations_V2.0.xsd"
EXPECTED = [["GetDeviceInformation",[90]],["SubscribeDeviceInformation",[90]],["UnsubscribeDeviceInformation",[90]],["GetDeviceConfiguration",[90]],["SetDeviceConfiguration",[90]],["SubscribeDeviceConfiguration",[90]],["UnsubscribeDeviceConfiguration",[90]],["GetDeviceStatus",[90]],["SubscribeDeviceStatus",[90]],["UnsubscribeDeviceStatus",[90,91]],["GetDeviceErrorMessages",[91]],["SubscribeDeviceErrorMessages",[91]],["UnsubscribeDeviceErrorMessages",[91]],["RestartDevice",[91]],["DeactivateDevice",[91]],["ActivateDevice",[91]],["GetServiceInformation",[91]],["SubscribeServiceInformation",[91]],["UnsubscribeServiceInformation",[91]],["GetServiceStatus",[91]],["SubscribeServiceStatus",[91]],["UnsubscribeServiceStatus",[91]],["StartService",[91,92]],["StopService",[92]],["RestartService",[92]]]
EXPECTED_SOURCES = {"1.0":["VDV301-2_V1.0_DE","VDV301-2_V1.0_EN"],"2.0":["VDV301-2_BASE_V2.0"],"2.1":["VDV301-2_BASE_V2.1"],"2.2":["DMS_V2.2"],"2.3":[],"2.4":["DMS_V2.4"]}

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def require(ok, message):
    if not ok:
        raise ValueError(message)
    print("OK  " + message)

def blob(filename):
    data = (ROOT / filename).read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()

def validate(m, schema):
    Draft202012Validator(schema).validate(m)
    require(m["policy"]["manufacturer_release_ready"] is False, "pilot is not manufacturer-release ready")
    require(m["policy"]["live_invocation_authorized"] is False, "pilot cannot authorize live invocation")
    base = load(m["profile_authority_source"])["classes"]
    authorities = {f:a for a,fs in base.items() for f in fs if f.startswith("IBIS-IP_DeviceManagementService_")}
    require(len(authorities) == 6, "six DMS profiles from existing explicit authority baseline")
    require({p["service_xsd"] for p in m["profiles"]} == set(authorities), "exact DMS profile set")
    require(len(m["profiles"]) == len(authorities), "profile identities unique")
    pdfs = {x["source_id"]: x for x in load(m["pdf_source_registry"])["sources"]}
    pins = {x["source_id"]: x for x in load(m["pdf_source_pins"])["sources"]}
    def loccheck(loc, p):
        sid = loc["source_id"]
        require(sid in p["document_source_ids"] and sid in pdfs and sid in pins, "locator in selected registered publication scope: " + sid)
        require(loc["sha256"] == pins[sid]["expected_sha256"], "locator matches exact PDF pin")
    total = terminal = automatic = verified = 0
    for p in m["profiles"]:
        file = p["service_xsd"]
        ver = p["service_version"]
        require(file == f"IBIS-IP_{SERVICE}_V{ver}.xsd", "exact version filename: " + ver)
        require(p["xsd_authority"] == authorities[file], "authority matches baseline: " + ver)
        require(p["profile_id"] == f"xsd:{SERVICE}@{ver}:{authorities[file]}", "exact profile ID: " + ver)
        require(p["service_xsd_blob"] == blob(file), "exact service XSD blob: " + ver)
        require(p["document_source_ids"] == EXPECTED_SOURCES[ver], "publication scope: " + ver)
        for sid in p["document_source_ids"]:
            require(sid in pdfs and sid in pins, "registered byte-pinned source: " + sid)
        if ver != "2.0":
            require(p["inventory_state"] == "not_started" and not p["operations"], "no back- or forward-propagated inventory: " + ver)
            continue
        require(p["inventory_state"] == "inventory_verified", "V2.0 visible inventory verified")
        verified += 1
        require(p["service_presence"]["obligation"] == "MANDATORY", "V2.0 service presence is required independently of operations")
        require(len(p["service_presence"]["evidence"]) == 1, "service-presence locator count")
        loccheck(p["service_presence"]["evidence"][0], p)
        require(p["service_presence"]["evidence"][0]["printed_pages"] == [89], "V2.0 service-presence visible clause p89")
        require([[o["operation"],o["inventory_locator"]["printed_pages"]] for o in p["operations"]] == EXPECTED, "V2.0 exact original Table 11 rows and page boundaries")
        byfile={x["file"]:x["git_blob"] for x in m["v20_dependency_closure"]}
        require(set(byfile)=={V20,COMMON,ENUMS}, "exact V2.0 dependency closure")
        for filename,sha in byfile.items():
            require(blob(filename)==sha, "dependency exact blob: " + filename)
        tree=ET.parse(ROOT/V20).getroot()
        common=ET.parse(ROOT/COMMON).getroot()
        enums=ET.parse(ROOT/ENUMS).getroot()
        includes=lambda t: {e.get("schemaLocation") for e in t.findall("xs:include",XS)}
        require(includes(tree)=={COMMON,ENUMS} and includes(common)=={ENUMS} and not includes(enums),"V2.0 include closure exact")
        globals_={e.get("name") for e in tree.findall("xs:element",XS)}
        group={e.get("name") for e in tree.findall("xs:group[@name='DeviceManagementServiceGroup']/xs:sequence/xs:element",XS)}
        common_types={e.get("name") for e in common.findall("xs:complexType",XS)}
        for o in p["operations"]:
            name=o["operation"]
            loccheck(o["inventory_locator"],p)
            require(o["inventory_locator"]["table"]=="Tabelle 11 / Table 11", name+" visible table identity")
            require(o["documented_inventory"]=="present", name+" original inventory presence")
            get=name.startswith("Get")
            sub=name.startswith("Subscribe")
            unsub=name.startswith("Unsubscribe")
            req=None if get or name in {"RestartDevice","ActivateDevice","DeactivateDevice"} else ("SubscribeRequestStructure" if sub else "UnsubscribeRequestStructure" if unsub else SERVICE+"."+name+"RequestStructure")
            resp=SERVICE+"."+name+"ResponseStructure" if get else "SubscribeResponseStructure" if sub else "UnsubscribeResponseStructure" if unsub else "DataAcceptedResponseStructure"
            require((o["documented_request_type"],o["documented_response_type"])==(req,resp),name+" documented message roles")
            candidates={SERVICE+"."+name+"Request",SERVICE+"."+name+"Response"}
            require(o["xsd_structure"]=={"service_global_elements":sorted(globals_&candidates),"service_group_members":sorted(group&candidates),"common_types":sorted(x for x in (req,resp) if x in common_types)},name+" exact structural-only link; no synthesized roots")
            require(o["obligation"]=="UNRESOLVED" and not o["obligation_evidence"] and o["condition"] is None,name+" support obligation deliberately unresolved")
            require(o["unsupported_response"] is None,name+" no invented unsupported-operation rule")
            require(o["automatic_probe_allowed"] is False,name+" automatic probe blocked")
            require(o["probe_policy"]==("passive_only" if get else "explicit_opt_in_required"),name+" independent conservative safety classification")
            total+=1
            terminal+=o["obligation"]!="UNRESOLVED"
            automatic+=o["automatic_probe_allowed"]
    require(m["counts"]=={"profiles":len(m["profiles"]),"inventories_verified":verified,"operations_recorded":total,"obligations_terminal":terminal,"obligations_unresolved":total-terminal,"automatic_probes_allowed":automatic},"all pilot counts derived from rows")
    state=load("00_START_HERE/CURRENT_STATE.json")
    sdk=load("sdk_manifest/manifest_v0.1.json")
    for x in (state["audit"],state["sdk"]):
        require(x["service_operation_obligation_manifest"]==MATRIX,"CURRENT_STATE matrix pointer")
        require(x["service_operation_obligation_counts"]==m["counts"],"CURRENT_STATE pilot counts")
    require(sdk["source_documents"]["service_operation_obligations"]==MATRIX,"SDK manifest matrix pointer")
    require(sdk["operation_model"]["obligation_pilot_counts"]==m["counts"],"SDK pilot counts")

def main():
    m=load(MATRIX)
    s=load(SCHEMA)
    Draft202012Validator.check_schema(s)
    validate(m,s)
    i=next(i for i,p in enumerate(m["profiles"]) if p["service_version"]=="2.0")
    def row(x): return x["profiles"][i]["operations"][0]
    def wrong_authority(x): next(p for p in x["profiles"] if p["service_version"]=="2.3")["xsd_authority"]="official"
    def missing_row(x): x["profiles"][i]["operations"].pop()
    def unknown_as_mandatory(x): row(x)["obligation"]="MANDATORY"
    def conditional_without_condition(x):
        o=row(x); o.update(obligation="CONDITIONAL",review_state="obligation_verified",obligation_evidence=[o["inventory_locator"]])
    def invented_root(x): row(x)["xsd_structure"]["service_global_elements"].append("DeviceManagementService.InventedRequest")
    def active_probe(x): row(x)["automatic_probe_allowed"]=True
    def incorrect_pin(x): row(x)["inventory_locator"]["sha256"]="0"*64
    def manufactured_ready(x): x["policy"]["manufacturer_release_ready"]=True
    def fake_optional(x):
        o=row(x); o.update(obligation="OPTIONAL",review_state="obligation_verified",obligation_evidence=[o["inventory_locator"]])
    for mutate in (wrong_authority,missing_row,unknown_as_mandatory,conditional_without_condition,invented_root,active_probe,incorrect_pin,manufactured_ready,fake_optional):
        bad=copy.deepcopy(m); mutate(bad)
        try:
            with redirect_stdout(io.StringIO()):
                validate(bad,s)
        except (ValueError, ValidationError):
            pass
        else:
            raise ValueError("negative control accepted: "+mutate.__name__)
        print("OK  negative control rejected: "+mutate.__name__)
    print("PASSED: DMS operation inventory foundation; 25 documented operations; all operation obligations unresolved; zero automated probes; 9 negative controls")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
