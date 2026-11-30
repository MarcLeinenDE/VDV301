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
MANDATORY = {"GetDeviceInformation", "GetDeviceConfiguration", "GetServiceInformation", "GetDeviceStatus", "GetServiceStatus"}
UNRESOLVED = {"RestartDevice", "DeactivateDevice", "RestartService"}
ARCH = ["VDV301-1_V1.0_DE", "VDV301-1_V1.0_EN"]
ERROR_VALUES = ["DataEstimated","FaultData","NoScheduleDataAvailable","DeviceMissing","NoServiceResponse","ImportantDataNotAvailable","DataNotValid"]
FAMILIES = ("DeviceInformation", "DeviceConfiguration", "DeviceStatus", "DeviceErrorMessages", "ServiceInformation", "ServiceStatus")

def fact(name):
    return {"fact":name,"equals":True}

def expected_condition(name):
    if name in MANDATORY or name in UNRESOLVED:
        return None
    if name=="SetDeviceConfiguration":
        return fact("device_id_automatic_assignment_unavailable")
    if name=="StartService":
        return {"all":[fact("configured_further_service_assigned_to_this_device"),fact("system_management_startup_context_confirmed")]}
    if name=="ActivateDevice":
        return fact("same_provider.same_profile.confirmed_support.DeactivateDevice")
    if name=="StopService":
        return {"all":[fact("configured_further_service_assigned_to_this_device"),fact("target_service_managed_by_this_device")]}
    family=next(f for f in FAMILIES if name.endswith(f))
    return {"any":[fact("same_provider.same_profile.confirmed_support."+verb+family) for verb in ("Get","Subscribe","Unsubscribe") if verb+family!=name]}

def condition_truth(c, facts):
    # Test-only tri-state evaluator. Unknown facts cannot trigger manufacturer fault.
    if "fact" in c:
        actual=facts.get(c["fact"])
        return None if actual is None else actual==c["equals"]
    if "not" in c:
        result=condition_truth(c["not"],facts)
        return None if result is None else not result
    key="all" if "all" in c else "any"
    results=[condition_truth(x,facts) for x in c[key]]
    if key=="all":
        return False if False in results else None if None in results else True
    return True if True in results else None if None in results else False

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


# V1.0 exact independent original tables 6 and 30; not generated from V2.0.
V10_NAMES = ["GetDeviceInformation","SubscribeDeviceInformation","UnsubscribeDeviceInformation","GetDeviceConfiguration","SetDeviceConfiguration","SubscribeDeviceConfiguration","UnsubscribeDeviceConfiguration","GetDeviceStatus","SubscribeDeviceStatus","UnsubscribeDeviceStatus","GetDeviceErrorMessages","SubscribeDeviceErrorMessages","UnsubscribeDeviceErrorMessages","RestartDevice","DeactivateDevice","ActivateDevice","GetServiceInformation","SubscribeServiceInformation","UnsubscribeServiceInformation","GetServiceStatus","SubscribeServiceStatus","UnsubscribeServiceStatus","StartService","StopService","RestartService"]
V10_EN_PAGES = [[62],[62],[62],[62],[62,63],[63],[63],[63],[63],[63],[63],[63],[63],[63],[63],[63],[63],[63],[63],[63,64],[64],[64],[64],[64],[64]]
V10_LEGACY = {"source_tag":"VDV-301-1.0","source_aggregate":"IBIS_IP_V1.0.xsd","source_aggregate_blob":"41289eaed2674a169fdf77a10a2eff293c76d5c4","root_map":"schema_profiles/VDV-301-1.0-root-map.csv","root_map_blob":"bd86594156578a04a75990388beb00162c011e2e","dependency_closure":[{"file":"IBIS-IP_DeviceManagementService_V1.0.xsd","git_blob":"602a963f91000d0d39e3c271bacb3c7aba73e6d4"},{"file":"IBIS-IP_common_V1.0.xsd","git_blob":"194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c"},{"file":"IBIS-IP_Enumerations_V1.0.xsd","git_blob":"a9bea5bc73003ed91ded8519db06c32c4067831d"}]}
V10_VISUAL = [{"source_id":"VDV301-2_V1.0_DE","artifact_id":9892036202,"artifact_sha256":"263b468f0d5752fa160e7d03e5097482c49e3e56650c8b33d014cc0cf5297030","run_id":33752224704,"render_kind":"local_render_from_pinned_archived_pdf","page_sha256":[{"page":54,"sha256":"5790e6cad71e867c31bbe076411ad7ebe1aa155378552fb3d46b85e7e2d043e1"},{"page":55,"sha256":"33892c47da4a990ecbd1d56371882537df24196d46c7c50714f9ba0ae926f006"},{"page":56,"sha256":"ddfacdfa5ec9ecc5e294ee45fd14c12207681b2460a65766a7ae519ebba1dbfe"}]},{"source_id":"VDV301-2_V1.0_EN","artifact_id":15405202414,"artifact_sha256":"bb7d3de46b06916248ab4b5671c040c4ca2e43e64e382d36c7bc195dc720e626","run_id":46476599364,"render_kind":"canonical_pinned_renderer","page_sha256":[{"page":62,"sha256":"5b6562662aca46a49d1445949e53dcff1c16b0caa3af1855360aa22399388fb0"},{"page":63,"sha256":"5307fc23ded7f6a748dfa1e45a0266ce073ac8950ff4a3c2935b2cd20b8afa10"},{"page":64,"sha256":"15340364b3cd739d266d24fc3ab7f70b91021cd8bae1a0d6d689fb3726a2e578"}]}]
V10_ROOTS = ["DeviceManagementService.GetDeviceConfigurationResponse","DeviceManagementService.GetDeviceErrorMessagesResponse","DeviceManagementService.GetDeviceInformationResponse","DeviceManagementService.GetDeviceStatusResponse","DeviceManagementService.GetServiceInformationResponse","DeviceManagementService.GetServiceStatusResponse","DeviceManagementService.RestartServiceRequest","DeviceManagementService.SetDeviceConfigurationRequest","DeviceManagementService.StartServiceRequest","DeviceManagementService.StopServiceRequest"]
def validate_v10(p, loccheck):
    require(p["inventory_state"]=="inventory_verified", "V1.0 independent inventory verified")
    require(p["legacy_root_authority"]==V10_LEGACY, "V1.0 exact upstream aggregate and dependency provenance")
    require(p["inventory_visual_evidence"]==V10_VISUAL, "V1.0 independent exact visual evidence references")
    for x in V10_LEGACY["dependency_closure"]:
        require(blob(x["file"])==x["git_blob"], "V1.0 exact dependency blob "+x["file"])
    require(blob(V10_LEGACY["root_map"])==V10_LEGACY["root_map_blob"],"V1.0 exact legacy root map blob")
    import csv
    with (ROOT/V10_LEGACY["root_map"]).open(encoding="utf-8",newline="") as f:
        rows=[r for r in csv.DictReader(f) if r["service_id"]==SERVICE and r["service_version"]=="1.0"]
    require(len(rows)==10 and sorted(r["root_element"] for r in rows)==V10_ROOTS,"V1.0 ten historical DMS roots")
    require(all(r["service_xsd"]=="IBIS-IP_DeviceManagementService_V1.0.xsd" and r["type_name"]==r["root_element"]+"Structure" and all(r[k]==V10_LEGACY[k] for k in ("source_tag","source_aggregate","source_aggregate_blob")) for r in rows),"V1.0 exact historical root/type/source pairs")
    tree=ET.parse(ROOT/"IBIS-IP_DeviceManagementService_V1.0.xsd").getroot()
    common=ET.parse(ROOT/"IBIS-IP_common_V1.0.xsd").getroot()
    enums=ET.parse(ROOT/"IBIS-IP_Enumerations_V1.0.xsd").getroot()
    includes=lambda t:{e.get("schemaLocation") for e in t.findall("xs:include",XS)}
    require(includes(tree)=={"IBIS-IP_common_V1.0.xsd","IBIS-IP_Enumerations_V1.0.xsd"} and includes(common)=={"IBIS-IP_Enumerations_V1.0.xsd"} and not includes(enums),"V1.0 exact dependency route")
    require(not tree.findall("xs:element",XS) and not tree.findall("xs:group",XS),"V1.0 service has no global roots or group")
    types={e.get("name") for e in tree.findall("xs:complexType",XS)}
    require(all(r["type_name"] in types for r in rows),"V1.0 historical adapter points to actual service types")
    ct={e.get("name") for e in common.findall("xs:complexType",XS)}
    require(p["service_presence"]["obligation"]=="MANDATORY" and len(p["service_presence"]["evidence"])==2,"V1.0 service presence independently supported")
    for e,sid,page,section in zip(p["service_presence"]["evidence"],EXPECTED_SOURCES["1.0"],[54,62],["7.1 Dienst DeviceManagementService","9.3 DeviceManagementService"]):
        loccheck(e,p)
        require(e["source_id"]==sid and e["printed_pages"]==[page] and e["section"]==section and e["table"] is None,"V1.0 exact language-specific service presence")
    require([o["operation"] for o in p["operations"]]==V10_NAMES,"V1.0 exact 25 operation names and order")
    require("supplemental_source_ids" not in p and "unsupported_semantics_review" not in p,"V1.0 no imported obligation/unsupported review")
    for i,o in enumerate(p["operations"]):
        n=o["operation"]; get=n.startswith("Get"); sub=n.startswith("Subscribe"); unsub=n.startswith("Unsubscribe")
        dev=n in {"RestartDevice","ActivateDevice","DeactivateDevice"}
        req=None if get or dev else "SubscribeRequestStructure" if sub else "UnsubscribeRequestStructure" if unsub else SERVICE+"."+n+"RequestStructure"
        resp=SERVICE+"."+n+"ResponseStructure" if get else "SubscribeResponseStructure" if sub else "UnsubscribeResponseStructure" if unsub else "DataAcceptedResponseStructure"
        require(o["documented_inventory"]=="present" and o["interaction_role"]=="client_request_provider_immediate_response" and (o["documented_request_type"],o["documented_response_type"])==(req,resp),n+" V1.0 exact message roles")
        kind="query" if get else "subscribe" if sub else "unsubscribe" if unsub else "device_control" if dev else "configuration_change" if n=="SetDeviceConfiguration" else "service_control"
        require(o["operation_kind"]==kind,n+" V1.0 operation kind")
        de,en=o["inventory_language_tracks"]
        require(o["inventory_locator"]==de["locator"],n+" primary DE locator retained")
        for track,sid,pages,section,table,literal_req in [(de,EXPECTED_SOURCES["1.0"][0],[55 if i<13 else 56],"7.1.1 Operationen des DeviceManagementService","Tabelle 6",req),(en,EXPECTED_SOURCES["1.0"][1],V10_EN_PAGES[i],"9.3.1 Operations of DeviceManagementService","Table 30","SubscribeRequestStructure;" if n=="SubscribeServiceInformation" else req)]:
            e=track["locator"]; loccheck(e,p)
            require(e["source_id"]==sid and e["printed_pages"]==pages and e["section"]==section and e["table"]==table,n+" V1.0 exact independent body locator")
            require((track["literal_request_type"],track["literal_response_type"])==(literal_req,resp),n+" V1.0 literal language-specific types retained")
        legacy=sorted(set(V10_ROOTS)&{SERVICE+"."+n+"Request",SERVICE+"."+n+"Response"})
        require(o["xsd_structure"]=={"service_global_elements":[],"service_group_members":[],"common_types":sorted(t for t in (req,resp) if t in ct),"legacy_aggregate_global_elements":legacy,"legacy_aggregate_group_members":legacy},n+" V1.0 exact historical root context not synthesized")
        require(o["obligation"]=="UNRESOLVED" and not o["obligation_evidence"] and o["condition"] is None and o["unsupported_response"] is None and o["review_state"]=="inventory_verified_obligation_pending" and "normative_review" not in o,n+" V1.0 no back-propagated support classification")
        require(o["automatic_probe_allowed"] is False and o["probe_policy"]==("passive_only" if get else "explicit_opt_in_required"),n+" V1.0 no automatic probes")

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
    def loccheck(loc, p, supplemental=False):
        sid = loc["source_id"]
        allowed=p["document_source_ids"]+(p.get("supplemental_source_ids",[]) if supplemental else [])
        require(sid in allowed and sid in pdfs and sid in pins, "locator in selected registered publication scope: " + sid)
        require(loc["sha256"] == pins[sid]["expected_sha256"], "locator matches exact PDF pin")
    total = terminal = automatic = verified = reviewed = 0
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
        if ver == "1.0":
            validate_v10(p, loccheck)
            verified += 1
            total += len(p["operations"])
            continue
        if ver != "2.0":
            require(p["inventory_state"] == "not_started" and not p["operations"] and "supplemental_source_ids" not in p and "unsupported_semantics_review" not in p and "legacy_root_authority" not in p and "inventory_visual_evidence" not in p, "no back- or forward-propagated inventory: " + ver)
            continue
        require(p["inventory_state"] == "inventory_verified", "V2.0 visible inventory verified")
        require("legacy_root_authority" not in p and "inventory_visual_evidence" not in p and all("inventory_language_tracks" not in o for o in p["operations"]), "V2.0 remains separate from legacy V1.0 context")
        require(p.get("supplemental_source_ids")==ARCH,"exact V2.0 referenced architecture DE/EN scope")
        require(all(a in pdfs and a in pins for a in ARCH),"referenced architecture sources pinned")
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
        er=p["unsupported_semantics_review"]
        require(er["exact_enum_blob"]==blob(ENUMS),"unsupported review pins exact enumerations")
        require(enums.find("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration[@value='OperationNotSupported']",XS) is None and er["operation_not_supported_enum_present"] is False,"no imported later unsupported enum")
        require(er["state"]=="not_uniquely_specified_in_checked_scope","no invented V2.0 unsupported response")
        require(len(er["base_evidence"])==1 and er["base_evidence"][0]["printed_pages"]==[55,56],"error-layer original clause")
        loccheck(er["base_evidence"][0],p)
        cls=er["common_evidence"]
        require([c["printed_pages"] for c in cls]==[[16],[33],[34]],"exact Common V2.0 ack/task/error body pages")
        require(all(c["source_id"]=="COMMON_V2.0" and c["sha256"]==pins["COMMON_V2.0"]["expected_sha256"] for c in cls),"Common locators exact source pin")
        require(cls[2]["section"]=="3.11 ErrorCodeEnumeration" and cls[2]["table"]=="Table 75","actual visible error enum table")
        actual=[e.get("value") for e in enums.findall("xs:simpleType[@name='ErrorCodeEnumeration']/xs:restriction/xs:enumeration",XS)]
        require(actual==ERROR_VALUES==er["visual_enum_values"],"all seven exact visible enum values match XSD")
        require(er["visual_evidence"]=={"run_id":46376619449,"artifact_id":15355799145,"artifact_sha256":"31b8cc9dfb814825bdacff9cd87dfead07f84a056985b0662027281658b0eb1b","page34_png_sha256":"d9cbe2dbed19659e5f4e1e450f105d4611f968278381d47cd7d42d47421bd3b2"},"exact verified visual fallback provenance")
        choice=common.find("xs:complexType[@name='DataAcceptedResponseStructure']/xs:choice",XS)
        require(choice is not None and [x.get("name") for x in choice.findall("xs:element",XS)]==["DataAcceptedResponseData","OperationErrorMessage"],"existing DRCOM10-002 selected-XSD choice preserved")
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
            expected="MANDATORY" if name in MANDATORY else "UNRESOLVED" if name in UNRESOLVED else "CONDITIONAL"
            require(o["obligation"]==expected,name+" exact reviewed support classification")
            require(o["condition"]==expected_condition(name),name+" exact source-derived condition; no cross-profile facts")
            nr=o["normative_review"]
            require(nr["transport_method"]==("GET" if req is None else "POST"),name+" V2.0 transport and safety separate")
            loccheck(nr["transport_locator"],p)
            require(nr["transport_locator"]["printed_pages"]==[41,42],name+" transport source clause")
            require(nr["condition_false_or_unknown_fault_allowed"] is False,name+" false/unknown condition cannot fault")
            require(nr["provider_support_assessment"]==("derived_core_system_function" if expected=="MANDATORY" else "unresolved_after_service_and_conventions_review" if expected=="UNRESOLVED" else "source_backed_conditional_inference"),name+" assessment strength separately recorded")
            for evidence in nr["review_evidence"]:
                loccheck(evidence,p,supplemental=name in {"StopService","RestartService"})
            if expected=="UNRESOLVED":
                require(not o["obligation_evidence"] and o["review_state"]=="obligation_reviewed_unresolved",name+" unresolved does not imply optional or absent")
            else:
                require(o["obligation_evidence"]==nr["review_evidence"] and o["review_state"]=="obligation_verified",name+" obligation evidence attached")
                pages={p for e in o["obligation_evidence"] for p in e["printed_pages"]}
                if expected=="MANDATORY":
                    require(14 in pages and 80 in pages and ({101,102}<=pages if name in {"GetDeviceStatus","GetServiceStatus"} else {70,71}<=pages),name+" core workflow not just inventory")
                elif name=="SetDeviceConfiguration":
                    require(93 in pages,name+" explicit fallback clause")
                elif name=="StartService":
                    require(72 in pages,name+" configured start clause")
                elif name=="ActivateDevice":
                    require({51,53,96}<=pages,name+" directional recovery clauses and exact operation body")
                elif name=="StopService":
                    a={e["source_id"]:set(e["printed_pages"]) for e in o["obligation_evidence"] if e["source_id"] in ARCH and 17 in e["printed_pages"]}
                    require(set(a)==set(ARCH) and 98 in pages,name+" both architecture functional clauses and exact StopService table")
                    require(all(any(e["source_id"]==sid and 18 in e["printed_pages"] for e in o["obligation_evidence"]) for sid in ARCH),name+" both diagnostics contexts")
                else:
                    require(52 in pages,name+" same-data triplet convention")
            reviewed+=1
            require(o["unsupported_response"] is None,name+" no invented unsupported-operation rule")
            require(o["automatic_probe_allowed"] is False,name+" automatic probe blocked")
            require(o["probe_policy"]==("passive_only" if get else "explicit_opt_in_required"),name+" independent conservative safety classification")
            total+=1
            terminal+=o["obligation"]!="UNRESOLVED"
            automatic+=o["automatic_probe_allowed"]
    require(m["counts"]=={"profiles":len(m["profiles"]),"inventories_verified":verified,"operations_recorded":total,"obligations_terminal":terminal,"obligations_unresolved":total-terminal,"automatic_probes_allowed":automatic,"obligations_reviewed":reviewed},"all pilot counts derived from rows")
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
    def unknown_as_mandatory(x): next(o for o in x["profiles"][i]["operations"] if o["operation"]=="RestartDevice")["obligation"]="MANDATORY"
    def conditional_without_condition(x):
        o=row(x); o.update(obligation="CONDITIONAL",review_state="obligation_verified",obligation_evidence=[o["inventory_locator"]])
    def invented_root(x): row(x)["xsd_structure"]["service_global_elements"].append("DeviceManagementService.InventedRequest")
    def active_probe(x): row(x)["automatic_probe_allowed"]=True
    def incorrect_pin(x): row(x)["inventory_locator"]["sha256"]="0"*64
    def manufactured_ready(x): x["policy"]["manufacturer_release_ready"]=True
    def fake_optional(x):
        o=row(x); o.update(obligation="OPTIONAL",review_state="obligation_verified",obligation_evidence=[o["inventory_locator"]])
    def wrong_peer(x):
        next(o for o in x["profiles"][i]["operations"] if o["operation"]=="SubscribeDeviceInformation")["condition"]={"fact":"other_profile.support","equals":True}
    def wrong_transport(x):
        next(o for o in x["profiles"][i]["operations"] if o["operation"]=="RestartDevice")["normative_review"]["transport_method"]="POST"
    def invented_unsupported(x):
        row(x)["unsupported_response"]={"representation":"OperationNotSupported","evidence":row(x)["inventory_locator"]}
    def no_core_evidence(x):
        row(x)["obligation_evidence"]=[row(x)["inventory_locator"]]
        row(x)["normative_review"]["review_evidence"]=[row(x)["inventory_locator"]]
    def reverse_recovery(x):
        o=next(o for o in x["profiles"][i]["operations"] if o["operation"]=="DeactivateDevice")
        o.update(obligation="CONDITIONAL",review_state="obligation_verified",condition=fact("same_provider.same_profile.confirmed_support.ActivateDevice"),obligation_evidence=o["normative_review"]["review_evidence"])
    def unconditional_stop(x):
        o=next(o for o in x["profiles"][i]["operations"] if o["operation"]=="StopService")
        o.update(obligation="MANDATORY",condition=None)
    def missing_arch(x):
        o=next(o for o in x["profiles"][i]["operations"] if o["operation"]=="StopService")
        o["obligation_evidence"]=[e for e in o["obligation_evidence"] if e["source_id"]!=ARCH[1]]
        o["normative_review"]["review_evidence"]=o["obligation_evidence"]
    def later_enum(x):
        x["profiles"][i]["unsupported_semantics_review"]["visual_enum_values"][-1]="OperationNotSupported"
    def missing_visual_enum(x):
        x["profiles"][i]["unsupported_semantics_review"]["common_evidence"].pop()

    j=next(j for j,p in enumerate(m["profiles"]) if p["service_version"]=="1.0")
    def missing_language(x): x["profiles"][j]["operations"][0]["inventory_language_tracks"].pop()
    def wrong_en_page(x): x["profiles"][j]["operations"][0]["inventory_language_tracks"][1]["locator"]["printed_pages"]=[64]
    def wrong_legacy_root(x): x["profiles"][j]["operations"][0]["xsd_structure"]["legacy_aggregate_global_elements"].clear()
    def fake_legacy_service_root(x): x["profiles"][j]["operations"][0]["xsd_structure"]["service_global_elements"].append("DeviceManagementService.GetDeviceInformationResponse")
    def erase_literal(x): next(o for o in x["profiles"][j]["operations"] if o["operation"]=="SubscribeServiceInformation")["inventory_language_tracks"][1]["literal_request_type"]="SubscribeRequestStructure"
    def missing_en_visual(x): x["profiles"][j]["inventory_visual_evidence"].pop()
    def v10_backpropagate(x): x["profiles"][j]["operations"][0].update(copy.deepcopy(row(x)))
    def wrong_aggregate(x): x["profiles"][j]["legacy_root_authority"]["source_aggregate_blob"]="0"*40
    for mutate in (missing_language,wrong_en_page,wrong_legacy_root,fake_legacy_service_root,erase_literal,missing_en_visual,v10_backpropagate,wrong_aggregate,wrong_authority,missing_row,unknown_as_mandatory,conditional_without_condition,invented_root,active_probe,incorrect_pin,manufactured_ready,fake_optional,wrong_peer,wrong_transport,invented_unsupported,no_core_evidence,reverse_recovery,unconditional_stop,missing_arch,later_enum,missing_visual_enum):
        bad=copy.deepcopy(m); mutate(bad)
        try:
            with redirect_stdout(io.StringIO()):
                validate(bad,s)
        except (ValueError, ValidationError):
            pass
        else:
            raise ValueError("negative control accepted: "+mutate.__name__)
        print("OK  negative control rejected: "+mutate.__name__)
    for o in m["profiles"][i]["operations"]:
        if o["obligation"]!="CONDITIONAL":
            continue
        c=o["condition"]
        leaves=c.get("any",c.get("all",[c]))
        keys=[x["fact"] for x in leaves]
        require(condition_truth(c,{}) is None,o["operation"]+" absent evidence stays unknown")
        require(condition_truth(c,{k:False for k in keys}) is False,o["operation"]+" explicit false condition")
        require(condition_truth(c,{k:True for k in keys}) is True,o["operation"]+" confirmed condition true")
        if "all" in c:
            require(condition_truth(c,{keys[0]:True}) is None,o["operation"]+" partial conjunction cannot trigger")
        if "any" in c:
            require(condition_truth(c,{keys[0]:True}) is True,o["operation"]+" a confirmed same-provider peer suffices")
    print("PASSED: DMS V1.0 bilingual inventory and V2.0 control follow-up; 50 operations, 22 terminal, 28 unresolved, zero automated probes; 26 negative controls")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
