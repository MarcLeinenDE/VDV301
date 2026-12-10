#!/usr/bin/env python3
"""Fail-closed structural/provenance guard for versioned post-freeze audit evidence."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

REG = "audit_registry/supplemental_findings_v0.1.json"
POLICY = "docs/pdf_xsd_semantic_audit/SUPPLEMENTAL_FINDING_POLICY_V0.1_2026-12-10.md"
BASE = "audit_registry/finding_provenance_baseline_2026-09-14.json"
BASE_BLOB = "5234317290e094962b9cde9662af856fe1fec6d1"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def load(root, path):
    return json.loads((root / path).read_text(encoding="utf-8"))

def blob(path):
    raw = path.read_bytes()
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()

def validate(root, state, reg):
    require(reg["registry_version"] == "0.1" and reg["kind"] == "post_freeze_audit_supplement", "registry identity")
    require(reg["policy"] == POLICY and (root / POLICY).is_file(), "supplement policy")
    require(reg["base"] == {"path": BASE, "git_blob": BASE_BLOB, "historical_count": 192}, "immutable base pointer")
    require(blob(root / BASE) == BASE_BLOB, "frozen baseline bytes")
    frozen = load(root, BASE)["inventory"]["entries"]
    legacy = {e["finding_id"] for e in frozen}
    require(len(frozen) == len(legacy) == 192, "frozen historical ID set")
    for path in ("audit_registry/finding_semantic_classification_v0.1.json",
                 "audit_registry/finding_source_locators_v0.1.json",
                 "audit_registry/pdf_locator_body_verification_v0.1.json",
                 "audit_registry/finding_version_scope_boundary_verification_v0.1.json"):
        entries = load(root, path)["entries"]
        require(len(entries) == 192 and {e["finding_id"] for e in entries} == legacy, "historical ID set unchanged: " + path)
    mapped = load(root, "sdk_manifest/known_issues_runtime_mapping_v0.1.json")["mappings"]
    require(all(e["finding_id"] in legacy for e in mapped), "no supplemental runtime consumption")
    require(reg["active_sdk_consumption"] is False, "supplement runtime consumption forbidden")
    entries = reg["entries"]
    ids = [e["finding_id"] for e in entries]
    require(len(ids) == len(set(ids)) and not legacy.intersection(ids), "unique supplemental identity outside frozen set")
    require(all(re.fullmatch(r"[A-Z0-9]+-[0-9]{3,}", i) for i in ids), "stable finding identity format")
    counts = {"supplemental_records": len(entries),
              "executable_confirmed": sum(e["state"] == "executable_confirmed" for e in entries),
              "context_verified": sum(e["state"] == "context_verified" for e in entries),
              "implemented": 0}
    require(reg["counts"] == counts, "supplemental counts")
    require(state["audit"]["supplemental_findings"] == {"registry": REG, "policy": POLICY, "validator": "tools/validate_supplemental_findings_v0_1.py", "counts": counts, "active_sdk_consumption": False}, "state supplemental pointer/count sync")
    pins = {e["source_id"]: e for e in load(root, "audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    sources = {e["source_id"]: e for e in load(root, "audit_registry/pdf_source_registry_v0.1.json")["sources"]}
    loci = set()
    for e in entries:
        require(e["state"] in ("executable_confirmed", "context_verified"), "supported terminal evidence state")
        require(e["defect_assessment"] in ("confirmed_pdf_defect", "cross_artifact_mismatch"), "supported assessment")
        require(e["normative_authority"] == "selected_xsd", "selected XSD authority")
        require(e["version_scope"] and e["sdk_disposition"]["profile_scope"] == e["version_scope"], "exact matched affected scope")
        require(all(x["authority"] == "official_release" and x["xsd_profile"] and x["version"] for x in e["version_scope"]), "v0.1 official affected profiles only")
        require(e["source_locators"] and e["xsd_locators"], "source and schema locators")
        for p in e["source_locators"]:
            require(p["source_id"] in pins and p["source_id"] in sources, "known PDF pin")
            pin, src = pins[p["source_id"]], sources[p["source_id"]]
            require(p["sha256"] == pin["expected_sha256"] and p["url"] == src["official_url"] and p["language"] == src["language"], "exact PDF source")
            require(p["printed_page"] > 0 and p["section"] and p["tables"] and all(n > 0 for n in p["tables"]), "visible body locator")
            require(p["body_status"] == "verified_prior_visual_review" and p["render_run"] > 0 and p["artifact_id"] > 0 and re.fullmatch(r"[0-9a-f]{64}", p["archive_sha256"]) and (root / p["report"]).is_file(), "visual evidence reference")
            locus = (e["service"], e["operation"], p["source_id"], p["printed_page"], tuple(p["tables"]), e["primary_issue_kind"])
            require(locus not in loci, "duplicate supplemental locus")
            loci.add(locus)
        selected = [x for x in e["xsd_locators"] if x["selected"]]
        require(selected, "selected exact schema locators")
        for x in e["xsd_locators"]:
            require(re.fullmatch(r"[0-9a-f]{40}", x["git_blob"]) and x["ref"] and x["component"] and x["xpath"] and x["line_hint"], "XSD locator provenance")
            if x["selected"]:
                require(blob(root / x["file"]) == x["git_blob"], "selected XSD blob drift")
        boundary = e["boundary"]
        require(boundary["state"] == "verified" and all(boundary[k] for k in ("predecessor", "first", "last", "successor")) and (root / boundary["evidence"]).is_file(), "boundary evidence")
        require(e["deduplication"].strip() and e["disproof"].strip() and e["reports"] and all((root / p).is_file() for p in e["reports"]), "context/disproof/evidence")
        if e["state"] == "executable_confirmed":
            ev = e["executable_evidence"]
            require(ev["result"] == "success" and ev["valid"] > 0 and ev["invalid"] > 0 and ev["errors"] and ev["schema_run"] > 0 and ev["handoff_run"] > 0 and ev["job_id"] > 0 and (root / ev["validator"]).is_file() and re.fullmatch(r"[0-9a-f]{40}", ev["head"]), "executable evidence pointers")
        for lang in ("de", "en"):
            require(all(e["diagnostic"][lang][k].strip() for k in ("title", "short", "long", "recommendation")), "complete bilingual diagnostic")
        d = e["sdk_disposition"]
        require(d["active_sdk_consumption"] is False, "no active supplemental SDK mapping")
        if d["activation_class"] == "xsd_invalid_advisory":
            require(d["state"] == "reviewed_not_implemented" and d["required_precondition"] == "xsd_result_invalid" and d["result_effect"] == "decorate_existing_invalid" and d["triggers"] and d["nontriggers"], "invalid-only advisory")
        else:
            require(d["activation_class"] == "no_runtime_diagnostic" and d["state"] == "not_applicable" and d["result_effect"] == "none", "documentation-only disposition")
    return counts

def check(root, state):
    reg = load(root, REG)
    counts = validate(root, state, reg)
    # Negative controls for actual persisted registry: no weakening legacy IDs,
    # authority, runtime result, pin, scope, diagnostics, or counts.
    mutations = [
        ("duplicate historic ID", lambda x: x["entries"][0].update(finding_id="JIS-005")),
        ("runtime enable", lambda x: x.update(active_sdk_consumption=True)),
        ("scope drift", lambda x: x["entries"][0]["sdk_disposition"].update(profile_scope=[])),
        ("changed PDF pin", lambda x: x["entries"][0]["source_locators"][0].update(sha256="0"*64)),
        ("wrong XSD blob", lambda x: x["entries"][0]["xsd_locators"][0].update(git_blob="0"*40)),
        ("missing bilingual diagnostic", lambda x: x["entries"][0]["diagnostic"]["de"].update(short="")),
        ("normative override", lambda x: x["entries"][0]["sdk_disposition"].update(result_effect="accept_invalid")),
        ("count drift", lambda x: x["counts"].update(supplemental_records=999)),
        ("changed base pin", lambda x: x["base"].update(git_blob="0"*40)),
    ]
    for label, mutate in mutations:
        broken = deepcopy(reg)
        mutate(broken)
        try:
            validate(root, state, broken)
        except ValueError:
            print("OK supplemental negative control rejected: " + label)
        else:
            raise ValueError("supplemental negative control accepted: " + label)
    print(f"PASSED: supplemental findings {counts}; historical 192 unchanged; {len(mutations)} negative controls; SDK consumption disabled")
