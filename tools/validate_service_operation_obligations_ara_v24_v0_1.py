#!/usr/bin/env python3
"""Independent pinned ARA V2.4 inventory, no live transmission or probe."""
from pathlib import Path
import copy
import json
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from validate_ara_v24_offline_boundaries import (
    verify_boundaries, test_ara_xml, test_dms_route_xml, git_blob, BLOBS, A, C23, E22
)

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "sdk_manifest/service_operation_obligations_ara_v24_v0.1.json"
SCHEMA = ROOT / "sdk_manifest/service_operation_obligations_ara_v24_v0.1.schema.json"
S = "AnalogRadioService"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def require(ok, label):
    if not ok:
        raise ValueError(label)

def verify_ara24(data):
    Draft202012Validator(load(SCHEMA)).validate(data)
    p = data["profiles"][0]
    sem = p["ara_semantic_review"]
    o = p["operations"][0]
    require(p["profile_id"] == "xsd:AnalogRadioService@2.4:candidate" and
            p["dependency_closure"] == {n:BLOBS[n] for n in (A,C23,E22)}, "exact candidate closure")
    require(p["candidate_provenance"]["explicit_opt_in_required"] and
            not p["candidate_provenance"]["official_promotion"], "candidate only")
    routes = load(ROOT/"sdk_manifest/routing_overrides_v0.1.json")["candidate_gates"]
    require(any(x.get("service_name")==S and x.get("service_version")=="2.4" and
                x.get("schema")==A and x.get("authority")=="candidate" and
                x.get("explicit_opt_in_required") is True for x in routes), "exact routing gate")
    require(o["operation"]=="SendTelegram" and o["operation_kind"]=="device_control" and
            o["transport_method"]=="POST" and o["invocation_effect"]=="external_transmission" and
            o["obligation"]=="UNRESOLVED" and o["condition"] is None and
            not o["automatic_probe_allowed"], "no invented duty or probe")
    require(o["immediate_response_schema_ref"] is None and o["response_context"] is None and
            not o["response_members"] and o["callback_context"] is None and
            o["unsupported_response"] is None, "no invented response/ACK/unsupported binding")
    require(not any(sem[n] for n in ("documented_families","parameterized_families","unpaired_get_operations")),
            "no subscription family")
    require(sem["documented_domain_bounds"]["AnalogChannel"]["documented_max"]==31 and
            sem["documented_domain_bounds"]["Repeats"]["documented_max"]==3 and
            not sem["domain_bounds_runtime_enforced"], "domain distinct from schema")
    require(git_blob(sem["offline_boundary_evidence"]["validator"]) ==
            sem["offline_boundary_evidence"]["validator_blob"], "exact boundary harness bytes")
    pins = {x["source_id"]:x["expected_sha256"] for x in
            load(ROOT/"audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    def check_locs(value):
        if isinstance(value,dict):
            if {"source_id","sha256","printed_pages"} <= value.keys():
                require(pins.get(value["source_id"])==value["sha256"] and
                        all(n>0 for n in value["printed_pages"]), "source pin")
            for child in value.values():
                check_locs(child)
        elif isinstance(value,list):
            for child in value:
                check_locs(child)
    check_locs(data)
    require((ROOT/p["normative_scope_review"]["source_review"]).is_file(), "tracked source report")
    verify_boundaries()
    return p

def test_ara24_negative_controls(data):
    tests=[
        ("missing operation",lambda p:p["operations"].pop()),
        ("duplicate operation",lambda p:p["operations"].append(p["operations"][0])),
        ("official promotion",lambda p:p.update(xsd_authority="official")),
        ("wrong dependency",lambda p:p["dependency_closure"].update({C23:"0"*40})),
        ("remove opt-in",lambda p:p["candidate_provenance"].update(explicit_opt_in_required=False)),
        ("promotion flag",lambda p:p["candidate_provenance"].update(official_promotion=True)),
        ("wrong PR",lambda p:p["candidate_provenance"].update(upstream_pr=29)),
        ("source drift",lambda p:p["operations"][0]["inventory_locator"].update(sha256="0"*64)),
        ("invent table number",lambda p:p["operations"][0]["detail_locator"].update(table="Table 1")),
        ("mandatory duty",lambda p:p["operations"][0].update(obligation="MANDATORY")),
        ("optional duty",lambda p:p["operations"][0].update(obligation="OPTIONAL")),
        ("read-only",lambda p:p["operations"][0].update(invocation_effect="read_only")),
        ("GET",lambda p:p["operations"][0].update(transport_method="GET")),
        ("probe",lambda p:p["operations"][0].update(automatic_probe_allowed=True)),
        ("operation alias",lambda p:p["operations"][0].update(operation="SendFFSKTelegram")),
        ("required transmitter",lambda p:p["operations"][0]["request_members"][5].update(min_occurs="1")),
        ("wrong transmitter",lambda p:p["operations"][0]["request_members"][5].update(name="TransmitterType")),
        ("invent response",lambda p:p["operations"][0].update(immediate_response_schema_ref={"root":"AnalogRadioService.SendTelegramResponse"})),
        ("invent callback",lambda p:p["operations"][0].update(callback_context={"payload_schema_ref":"SendTelegram"})),
        ("invent unsupported",lambda p:p["operations"][0].update(unsupported_response={"state":"OperationNotSupported"})),
        ("ACK binding",lambda p:p["ara_semantic_review"].update(common_generic_response_binding="DataAcceptedResponseStructure")),
        ("family",lambda p:p["ara_semantic_review"]["documented_families"].append("RadioTelegram")),
        ("unpaired Get",lambda p:p["ara_semantic_review"]["unpaired_get_operations"].append("SendTelegram")),
        ("domain enforcement",lambda p:p["ara_semantic_review"].update(domain_bounds_runtime_enforced=True)),
        ("domain limit drift",lambda p:p["ara_semantic_review"]["documented_domain_bounds"]["Repeats"].update(documented_max=4)),
        ("hex restriction",lambda p:p["ara_semantic_review"].update(raw_telegram_schema_opaque_string=False)),
        ("DMS substitution",lambda p:p["ara_semantic_review"]["separate_dms_route_observation"].update(dependency_substitution_allowed=True)),
        ("runtime ingestion",lambda p:p["ara_semantic_review"].update(supplemental_runtime_consumption=True)),
        ("live authorization",lambda p:p["ara_semantic_review"].update(live_invocation_authorized=True)),
        ("minimum deployment",lambda p:p["service_presence"].update(minimum_instances=1)),
    ]
    for label,mutate in tests:
        trial=copy.deepcopy(data)
        mutate(trial["profiles"][0])
        try:
            verify_ara24(trial)
        except (ValueError,ValidationError):
            print("OK ARA V2.4 manifest negative control rejected:",label)
        else:
            raise ValueError("unexpected accepted mutation: "+label)
    return len(tests)

def test_ara24_xml():
    return test_ara_xml()

if __name__=="__main__":
    data=load(MANIFEST)
    verify_ara24(data)
    n=test_ara24_negative_controls(data)
    v,i=test_ara24_xml()
    dv,di=test_dms_route_xml()
    require((n,v,i,dv,di)==(30,22,41,8,8),"exact controls")
    print(f"PASSED: ARA V2.4 candidate one reviewed unresolved operation; no family; {n} negative controls; {v}/{i} ARA XML valid/invalid; {dv}/{di} separate DMS valid/invalid; zero probes")
