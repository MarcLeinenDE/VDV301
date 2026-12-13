#!/usr/bin/env python3
"""Additive documentation-only supplemental lane; no executable authority."""
from copy import deepcopy
from pathlib import Path
import re
from validate_supplemental_findings_v0_1 import (
    BASE, BASE_BLOB, REG as LEGACY_REG, check as check_legacy, load, require
)

REG = "audit_registry/supplemental_documentation_findings_v0.2.json"
POLICY = "docs/pdf_xsd_semantic_audit/SUPPLEMENTAL_FINDING_POLICY_V0.2_2026-12-13.md"
VALIDATOR = "tools/validate_supplemental_documentation_findings_v0_2.py"
SCOPE_KEYS = {"source_id", "version", "authority", "xsd_profile"}
LOC_KEYS = {"source_id", "sha256", "url", "language", "printed_page",
            "section", "locator_kind", "tables", "role", "body_status",
            "render_run", "artifact_id", "archive_sha256", "report"}
ENTRY_KEYS = {"finding_id", "service", "operation", "state",
              "defect_assessment", "normative_authority", "primary_issue_kind",
              "version_scope", "claim", "source_locators", "boundary",
              "deduplication", "disproof", "diagnostic", "sdk_disposition", "reports"}
NO_RUNTIME = {"state": "not_applicable", "activation_class": "no_runtime_diagnostic",
              "required_precondition": "none", "result_effect": "none",
              "profile_scope": [], "triggers": [], "active_sdk_consumption": False}

def nonblank(value):
    return isinstance(value, str) and bool(value.strip())

def positive(value):
    return type(value) is int and value > 0

def keys(value, expected, message):
    require(isinstance(value, dict) and set(value) == expected, message)

def evidence_file(root, name):
    require(nonblank(name), "evidence path")
    path = Path(name)
    require(not path.is_absolute() and ".." not in path.parts
            and path.parts[0] == "docs" and (root / path).is_file()
            and (root / path).resolve().is_relative_to(root.resolve()),
            "tracked report path under docs")

def counts_for(entries, legacy):
    local = {"documentation_records": len(entries), "implemented": 0}
    total = deepcopy(legacy["counts"])
    total["supplemental_records"] += len(entries)
    total["context_verified"] += len(entries)
    total["documentation_only"] = len(entries)
    return local, total

def validate(root, state, reg, legacy):
    keys(reg, {"registry_version", "kind", "policy", "legacy_registry", "base",
               "active_sdk_consumption", "counts", "entries"}, "documentation registry fields")
    require(reg["registry_version"] == "0.2" and reg["kind"] == "post_freeze_documentation_supplement",
            "documentation registry identity")
    require(reg["policy"] == POLICY and (root / POLICY).is_file()
            and reg["legacy_registry"] == LEGACY_REG, "documentation policy/legacy link")
    require(reg["base"] == legacy["base"] == {"path": BASE, "git_blob": BASE_BLOB,
            "historical_count": 192}, "immutable historical baseline pointer")
    require(reg["active_sdk_consumption"] is False, "documentation SDK ingestion forbidden")
    require(isinstance(reg["entries"], list), "documentation entries list")
    entries = reg["entries"]
    local, total = counts_for(entries, legacy)
    require(reg["counts"] == local, "documentation count drift")
    require(state["audit"]["supplemental_documentation_findings"] ==
            {"registry": REG, "policy": POLICY, "validator": VALIDATOR,
             "counts": local, "active_sdk_consumption": False}, "documentation state pointer/count sync")
    require(state["audit"]["supplemental_findings_total_counts"] == total, "combined supplemental count sync")
    frozen = load(root, BASE)["inventory"]["entries"]
    ids = {e["finding_id"] for e in frozen} | {e["finding_id"] for e in legacy["entries"]}
    runtime = load(root, "sdk_manifest/known_issues_runtime_mapping_v0.1.json")["mappings"]
    runtime_ids = {e["finding_id"] for e in runtime}
    pins = {e["source_id"]: e for e in load(root, "audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    sources = {e["source_id"]: e for e in load(root, "audit_registry/pdf_source_registry_v0.1.json")["sources"]}
    loci = set()
    for e in entries:
        keys(e, ENTRY_KEYS, "documentation entry fields (no executable evidence or XSD locators)")
        fid = e["finding_id"]
        require(nonblank(fid) and re.fullmatch(r"[A-Z0-9]+-[0-9]{3,}", fid)
                and fid not in ids and fid not in runtime_ids, "unique documentation finding ID")
        ids.add(fid)
        require(e["state"] == "context_verified" and e["defect_assessment"] == "confirmed_pdf_defect"
                and e["normative_authority"] == "documentation_only", "documentation-only authority and assessment")
        for field in ("service", "operation", "primary_issue_kind", "claim", "deduplication", "disproof"):
            require(nonblank(e[field]), "documentation context: " + field)
        require(isinstance(e["version_scope"], list) and e["version_scope"], "affected publication scope")
        affected = set()
        for scope in e["version_scope"]:
            keys(scope, SCOPE_KEYS, "publication scope fields")
            sid = scope["source_id"]
            require(sid in pins and sid in sources and sid not in affected, "unique pinned affected publication")
            require(scope["version"] == sources[sid]["version"] and nonblank(scope["version"])
                    and scope["authority"] == "documentation_only" and scope["xsd_profile"] is None,
                    "exact PDF version without executable authority")
            affected.add(sid)
        require(isinstance(e["reports"], list) and e["reports"], "documentation reports")
        for path in e["reports"]:
            evidence_file(root, path)
        require(isinstance(e["source_locators"], list) and e["source_locators"], "visible body locators")
        affected_loci = set()
        for p in e["source_locators"]:
            keys(p, LOC_KEYS, "documentation locator fields")
            sid = p["source_id"]
            require(sid in pins and sid in sources, "known pinned PDF locator")
            pin, src = pins[sid], sources[sid]
            require(p["sha256"] == pin["expected_sha256"] and p["url"] == src["official_url"]
                    and p["language"] == src["language"], "exact PDF source")
            require(positive(p["printed_page"]) and nonblank(p["section"]), "actual page and section")
            require(p["locator_kind"] in ("table", "prose", "bibliography", "history")
                    and isinstance(p["tables"], list), "explicit visible locator kind")
            if p["locator_kind"] == "table":
                require(p["tables"] and all(positive(n) for n in p["tables"])
                        and len(set(p["tables"])) == len(p["tables"]), "table locus needs real table numbers")
            else:
                require(p["tables"] == [], "table-less body locus must not invent table numbers")
            require(p["role"] in ("affected", "comparison"), "explicit locator role")
            if p["role"] == "affected":
                affected_loci.add(sid)
            require(p["body_status"] == "verified_prior_visual_review" and positive(p["render_run"])
                    and positive(p["artifact_id"]) and isinstance(p["archive_sha256"], str)
                    and re.fullmatch(r"[0-9a-f]{64}", p["archive_sha256"]), "visible archive provenance")
            evidence_file(root, p["report"])
            require(p["report"] in e["reports"], "locator report included in entry")
            locus = (e["service"], e["operation"], e["primary_issue_kind"], sid,
                     p["printed_page"], p["section"].strip(), tuple(sorted(p["tables"])))
            require(locus not in loci, "duplicate documentation locus")
            loci.add(locus)
        require(affected_loci == affected, "exact affected PDF scope equals affected body sources")
        boundary = e["boundary"]
        keys(boundary, {"state", "predecessor", "first", "last", "successor", "evidence"}, "boundary fields")
        require(boundary["state"] == "verified" and all(nonblank(boundary[k])
                for k in ("predecessor", "first", "last", "successor")), "checked publication boundaries")
        evidence_file(root, boundary["evidence"])
        require(boundary["evidence"] in e["reports"], "boundary report included in entry")
        keys(e["diagnostic"], {"de", "en"}, "bilingual documentation diagnostic")
        for lang in ("de", "en"):
            keys(e["diagnostic"][lang], {"title", "short", "long", "recommendation"}, "diagnostic fields")
            require(all(nonblank(x) for x in e["diagnostic"][lang].values()), "complete bilingual diagnostic")
        keys(e["sdk_disposition"], set(NO_RUNTIME), "documentation SDK fields")
        require(e["sdk_disposition"] == NO_RUNTIME and
                e["sdk_disposition"]["active_sdk_consumption"] is False, "documentation has no executable profile, trigger or result effect")
    return total

def fixture(root, reg):
    # Nonpersisted synthetic structure fixture, not an accepted finding or evidence verdict.
    report = "docs/pdf_xsd_semantic_audit/PHASE_C_TVS_V24_REFERENCE_BOUNDARY_REVIEW_2026-12-13.md"
    pins = {x["source_id"]: x for x in load(root, "audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    sources = {x["source_id"]: x for x in load(root, "audit_registry/pdf_source_registry_v0.1.json")["sources"]}
    def locator(sid, page, section, kind, tables, run, artifact, digest, path, role="affected"):
        return {"source_id": sid, "sha256": pins[sid]["expected_sha256"],
                "url": sources[sid]["official_url"], "language": sources[sid]["language"],
                "printed_page": page, "section": section, "locator_kind": kind,
                "tables": tables, "role": role, "body_status": "verified_prior_visual_review",
                "render_run": run, "artifact_id": artifact, "archive_sha256": digest, "report": path}
    early = "docs/pdf_xsd_semantic_audit/PHASE_C_TVS_V21_SOURCE_AND_COMMON_V10_REVIEW_2026-12-13.md"
    a = (49123782410, 16679914290, "112ebb9cb66b3c34e17315f5c0cae114be78ee5e68b7a8a9fcfbb6c8a823e7fe", early)
    b = (49139842454, 16686553635, "8fe7abe3143ae9d01c7dce7f690a933ab3551fc1a518ae394f44309704b16b56", report)
    c = (48423523322, 16342363242, "ec56f7d4c3290cb2848d7f016d2f44b25fc6fcf4286f312e222de85bc37d5f0c",
         "docs/pdf_xsd_semantic_audit/PHASE_C_JIS_V10_COMMON_SOURCE_REVIEW_01_20_2026-12-10.md")
    scope = [{"source_id": sid, "version": sources[sid]["version"], "authority": "documentation_only",
              "xsd_profile": None} for sid in ("TVS_V2.1", "TVS_V2.4")]
    diagnostic = {lang: {k: "synthetic fixture only" for k in ("title", "short", "long", "recommendation")}
                  for lang in ("de", "en")}
    result = deepcopy(reg)
    result["entries"].append({"finding_id": "TEST-999999", "service": "FixtureService", "operation": "FixtureReference",
        "state": "context_verified", "defect_assessment": "confirmed_pdf_defect", "normative_authority": "documentation_only",
        "primary_issue_kind": "fixture_only", "version_scope": scope, "claim": "nonpersisted structural fixture only",
        "source_locators": [
            locator("TVS_V2.1", 14, "3.1.2", "table", [2], *a),
            locator("TVS_V2.4", 14, "3.2", "prose", [], *b),
            locator("TVS_V2.4", 20, "References (2)", "bibliography", [], *b),
            locator("TVS_V2.4", 18, "4.3.2", "history", [], *b),
            locator("COMMON_V1.0", 19, "1.48", "table", [48], *c, role="comparison")],
        "boundary": {"state": "verified", "predecessor": "fixture", "first": "fixture",
                     "last": "fixture", "successor": "fixture", "evidence": report},
        "deduplication": "fixture only", "disproof": "fixture only", "diagnostic": diagnostic,
        "sdk_disposition": deepcopy(NO_RUNTIME), "reports": [report, early, c[-1]]})
    return result

def synchronized(root, state, reg, legacy):
    state, reg = deepcopy(state), deepcopy(reg)
    local, total = counts_for(reg["entries"], legacy)
    reg["counts"] = local
    state["audit"]["supplemental_documentation_findings"]["counts"] = local
    state["audit"]["supplemental_findings_total_counts"] = total
    return state, reg

def check(root, state):
    # Legacy check retains all original rules and all nine original negative controls.
    check_legacy(root, state)
    legacy = load(root, LEGACY_REG)
    reg = load(root, REG)
    total = validate(root, state, reg, legacy)
    sample_state, sample = synchronized(root, state, fixture(root, reg), legacy)
    validate(root, sample_state, sample, legacy)
    print("OK documentation positive fixture: exact PDF scope incl. V2.4; table/prose/bibliography/history; comparison; no executable authority")
    # Use last entry (synthetic fixture), isolate mutations from count checks.
    mutations = [
        ("historic ID collision", lambda e: e.update(finding_id=load(root, BASE)["inventory"]["entries"][0]["finding_id"])),
        ("legacy supplemental ID collision", lambda e: e.update(finding_id=legacy["entries"][0]["finding_id"])),
        ("selected-XSD authority", lambda e: e.update(normative_authority="selected_xsd")),
        ("executable evidence injection", lambda e: e.update(executable_evidence={})),
        ("XSD locator injection", lambda e: e.update(xsd_locators=[])),
        ("candidate promoted to official", lambda e: e["version_scope"][1].update(authority="official_release")),
        ("candidate executable profile", lambda e: e["version_scope"][1].update(xsd_profile="IBIS-IP_TicketValidationService_V2.4.xsd")),
        ("wrong PDF version", lambda e: e["version_scope"][0].update(version="2.4")),
        ("scope truncated", lambda e: e["version_scope"].pop()),
        ("duplicate affected publication", lambda e: e["version_scope"].append(deepcopy(e["version_scope"][0]))),
        ("comparison mislabeled affected", lambda e: e["source_locators"][-1].update(role="affected")),
        ("missing PDF pin", lambda e: e["source_locators"][0].update(sha256="0"*64)),
        ("wrong official URL", lambda e: e["source_locators"][0].update(url="https://invalid.example/")),
        ("table without number", lambda e: e["source_locators"][0].update(tables=[])),
        ("invented bibliography table", lambda e: e["source_locators"][2].update(tables=[99])),
        ("TOC instead of body", lambda e: e["source_locators"][1].update(locator_kind="toc")),
        ("blank prose locator", lambda e: e["source_locators"][1].update(section="")),
        ("duplicate locus", lambda e: e["source_locators"].append(deepcopy(e["source_locators"][0]))),
        ("missing render run", lambda e: e["source_locators"][0].update(render_run=0)),
        ("bad archive digest", lambda e: e["source_locators"][0].update(archive_sha256="bad")),
        ("missing report", lambda e: e["source_locators"][0].update(report="docs/missing.md")),
        ("unverified boundary", lambda e: e["boundary"].update(state="unresolved")),
        ("missing bilingual diagnostic", lambda e: e["diagnostic"]["de"].update(short="")),
        ("runtime ingestion", lambda e: e["sdk_disposition"].update(active_sdk_consumption=True)),
        ("XML result override", lambda e: e["sdk_disposition"].update(result_effect="accept_invalid")),
        ("runtime trigger", lambda e: e["sdk_disposition"].update(triggers=["invalid"])),
        ("runtime profile", lambda e: e["sdk_disposition"].update(profile_scope=e["version_scope"])),
        ("executable finding state", lambda e: e.update(state="executable_confirmed")),
    ]
    failures = 0
    def rejects(label, st, candidate):
        try:
            validate(root, st, candidate, legacy)
        except (ValueError, KeyError, TypeError):
            print("OK documentation negative control rejected: " + label)
        else:
            raise ValueError("documentation negative control accepted: " + label)
    for label, mutate in mutations:
        broken = deepcopy(sample)
        mutate(broken["entries"][-1])
        rejects(label, sample_state, broken)
        failures += 1
    for label, mutate in [
        ("documentation lane count drift", lambda x: x["counts"].update(documentation_records=999)),
        ("lane SDK activation", lambda x: x.update(active_sdk_consumption=True)),
        ("frozen baseline drift", lambda x: x["base"].update(git_blob="0"*40)),
    ]:
        broken = deepcopy(sample)
        mutate(broken)
        rejects(label, sample_state, broken)
        failures += 1
    bad_state = deepcopy(sample_state)
    bad_state["audit"]["supplemental_findings_total_counts"]["context_verified"] += 1
    rejects("combined count drift", bad_state, sample)
    failures += 1
    bad_state = deepcopy(sample_state)
    bad_state["audit"]["supplemental_documentation_findings"]["validator"] = "wrong.py"
    rejects("state validator pointer drift", bad_state, sample)
    failures += 1
    # Second entry with different ID but same locus must also fail with synchronized counts.
    broken = deepcopy(sample)
    duplicate = deepcopy(broken["entries"][-1])
    duplicate["finding_id"] = "TEST-999998"
    broken["entries"].append(duplicate)
    st, broken = synchronized(root, sample_state, broken, legacy)
    rejects("cross-entry duplicate locus", st, broken)
    failures += 1
    print(f"PASSED: documentation supplemental v0.2: {reg['counts']}; combined {total}; 1 positive fixture; {failures} negative controls; no SDK consumption")
