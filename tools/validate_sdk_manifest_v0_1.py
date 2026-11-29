#!/usr/bin/env python3
"""Self-test for the audit-derived VDV301 SDK manifest baseline v0.1."""

from __future__ import annotations

import json
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SDK = ROOT / "sdk_manifest"
XS_NS = "http://www.w3.org/2001/XMLSchema"


def load_json(name: str):
    path = SDK / name
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def expect(label: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(label)
    print(f"OK  {label}")


def main() -> int:
    manifest = load_json("manifest_v0.1.json")
    result_schema = load_json("public_result_contract_v0.1.schema.json")
    overrides = load_json("routing_overrides_v0.1.json")
    runtime_mapping = load_json("known_issues_runtime_mapping_v0.1.json")
    source_locators = json.loads((ROOT / manifest["source_documents"]["finding_source_locators"]).read_text(encoding="utf-8"))

    expect("manifest version is 0.1", manifest["manifest_version"] == "0.1")
    expect("routing overrides version matches manifest", overrides["manifest_version"] == manifest["manifest_version"])
    expect("public result schema is JSON Schema 2020-12", result_schema["$schema"].endswith("2020-12/schema"))

    invariants = manifest["invariants"]
    expect("latest-XSD-wins is disabled", invariants["latest_xsd_wins"] is False)
    expect("latest-dependency-wins is disabled", invariants["latest_dependency_wins"] is False)
    expect("latest external protocol version wins is disabled", invariants["latest_external_protocol_version_wins"] is False)
    expect("candidate selection is explicit only", invariants["candidate_selection_is_explicit_only"] is True)
    expect("operation inventory is not derived from XSD group only", invariants["operation_inventory_from_xsd_group_only"] is False)

    forbidden = set(manifest["public_result_contract"]["forbidden_contract_fields"])
    public_props = set(result_schema.get("properties", {}))
    expect("public contract exposes none of the forbidden internal fields", forbidden.isdisjoint(public_props))
    expect("field_validated is explicitly forbidden", "field_validated" in forbidden)
    expect("public result carries check_id", "check_id" in public_props)
    expect("public result carries authority", "authority" in public_props)
    expect("public result carries severity", "severity" in public_props)

    knowledge = manifest["known_issues_knowledge"]
    runtime_counts = runtime_mapping["counts"]
    expected_runtime_distribution = {
        "candidate": runtime_counts["semantic_candidate_count"],
        "not_applicable": runtime_counts["semantic_not_applicable_count"],
        "not_designed": runtime_counts["semantic_not_designed_count"],
        "reviewed": runtime_counts["reviewed_mapping_count"],
    }
    expect("Known-Issues runtime distribution matches runtime-mapping manifest", knowledge["runtime_match_distribution"] == expected_runtime_distribution)
    expect("Known-Issues runtime distribution covers all findings", sum(knowledge["runtime_match_distribution"].values()) == knowledge["finding_count"])
    expect("Known-Issues reviewed count matches runtime-mapping manifest", knowledge["reviewed_mapping_count"] == runtime_counts["reviewed_mapping_count"])
    expect("Known-Issues candidate count matches runtime-mapping manifest", knowledge["candidate_mapping_count"] == runtime_counts["semantic_candidate_count"])
    expect("Known-Issues not-designed count matches runtime-mapping manifest", knowledge["not_designed_mapping_count"] == runtime_counts["semantic_not_designed_count"])
    expect("Known-Issues not-applicable count matches runtime-mapping manifest", knowledge["not_applicable_mapping_count"] == runtime_counts["semantic_not_applicable_count"])
    expect("Known-Issues implemented count matches runtime-mapping manifest", knowledge["runtime_mapping_implemented_count"] == runtime_counts["implemented_count"])

    expect("source-locator manifest path matches Known-Issues knowledge", knowledge["source_locator_manifest"] == manifest["source_documents"]["finding_source_locators"])
    expect("source-locator schema path matches Known-Issues knowledge", knowledge["source_locator_schema"] == manifest["source_documents"]["finding_source_locator_schema"])
    locator_counts = source_locators["counts"]
    expect("source-locator entry count matches SDK manifest", knowledge["source_locator_entry_count"] == locator_counts["locator_entry_count"])
    expect("source-locator complete count matches SDK manifest", knowledge["source_locator_complete_count"] == locator_counts["coverage_complete_count"])
    expect("source-locator partial count matches SDK manifest", knowledge["source_locator_partial_count"] == locator_counts["coverage_partial_count"])
    expect("source-locator remaining count matches SDK manifest", knowledge["source_locator_remaining_count"] == locator_counts["remaining_finding_count"])
    expect("source-locator manifest preserves selected-XSD authority", source_locators["policy"]["selected_xsd_remains_normative"] is True)

    root_map = ROOT / manifest["storage_model"]["legacy_root_metadata"]
    expect("legacy V1.0 root map exists", root_map.is_file())

    # Candidate dependency resources must exist and must never be implicit official.
    for item in overrides.get("candidate_dependency_resources", []):
        schema = ROOT / item["schema"]
        expect(f"candidate dependency exists: {item['schema']}", schema.is_file())
        expect(f"candidate dependency authority is candidate: {item['schema']}", item["authority"] == "candidate")
        expect(f"candidate dependency requires explicit context: {item['schema']}", item.get("explicit_candidate_context_required") is True)

    for item in overrides.get("candidate_gates", []):
        schema = ROOT / item["schema"]
        expect(f"candidate schema exists: {item['schema']}", schema.is_file())
        expect(f"candidate authority is candidate: {item['schema']}", item["authority"] == "candidate")
        expect(f"candidate opt-in is required: {item['schema']}", item.get("explicit_opt_in_required") is True)

    for item in overrides.get("integration_only_gates", []):
        schema = ROOT / item["schema"]
        expect(f"integration-only schema exists: {item['schema']}", schema.is_file())
        expect(f"integration-only authority is integration: {item['schema']}", item["authority"] == "integration")
        expect(f"integration-only opt-in is required: {item['schema']}", item.get("explicit_opt_in_required") is True)

    for item in overrides.get("legacy_root_profiles", []):
        expect(f"legacy service XSD exists: {item['service_xsd']}", (ROOT / item["service_xsd"]).is_file())
        expect(f"legacy root-map reference exists for {item['service_name']}", (ROOT / item["root_map"]).is_file())

    # Non-XSD routes should not silently claim an ordinary XSD profile.
    non_xsd = {(x["service_name"], x["service_version"]): x for x in overrides.get("non_xsd_routes", [])}
    expect("TimeService V1.0 non-XSD route exists", ("TimeService", "1.0") in non_xsd)
    expect("TimeService uses protocol_discovery_profile", non_xsd[("TimeService", "1.0")]["validation_kind"] == "protocol_discovery_profile")
    expect("HTMLDisplay V2.1 non-XSD route exists", ("HTMLDisplayService", "2.1") in non_xsd)
    expect("HTMLDisplay V2.2 non-XSD route exists", ("HTMLDisplayService", "2.2") in non_xsd)
    expect("HTMLDisplay V2.2a non-XSD route exists", ("HTMLDisplayService", "2.2a") in non_xsd)

    # Special routing facts must be present.
    aliases = overrides.get("aliases", [])
    expect(
        "TicketingService legacy alias is preserved",
        any(x.get("public_service_name") == "TicketingService" and x.get("schema_filename_token") == "TicketInformationService" for x in aliases),
    )
    doc_routes = overrides.get("document_to_schema_routes", [])
    expect(
        "TVS document 2.3 -> schema 2.2 route is preserved",
        any(x.get("service_name") == "TicketValidationService" and x.get("document_version") == "2.3" and x.get("schema_version") == "2.2" for x in doc_routes),
    )
    # VDS-001: a service version is not interchangeable with the IBIS-IP base version.
    vds = "VideoDisplayService"
    unresolved = overrides.get("unresolved_strict_xsd_profiles", [])
    expect("VDS-001 V1.0 strict profile explicitly unresolved", sum(x.get("service_name") == vds and x.get("document_version") == "1.0" for x in unresolved) == 1)
    expect("VDS-001 V2.0 not marked unresolved", not any(x.get("service_name") == vds and x.get("document_version") == "2.0" for x in unresolved))
    expect("VDS-001 no V1.0 document-to-schema substitution", not any(x.get("service_name") == vds and x.get("document_version") == "1.0" for x in doc_routes))
    expect("VDS-001 no V1.0 alias", not any(x.get("public_service_name") == vds and x.get("service_version") == "1.0" for x in aliases))
    for key in ("legacy_root_profiles", "official_historical_backfills", "candidate_gates", "integration_only_gates", "non_xsd_routes"):
        expect(f"VDS-001 no invented V1.0 route in {key}", not any(x.get("service_name") == vds and x.get("service_version") == "1.0" for x in overrides.get(key, [])))
    roots = load_json("root_schema_authority_v0.1.json")["classes"]
    expect("VDS-001 V2.0 exact service file in official authority inventory", "IBIS-IP_VideoDisplayService_V2.0.xsd" in roots["official"])
    expect("VDS-001 no V1.0 service root", not any("videodisplayservice_v1.0" in p.name.lower() for p in ROOT.glob("*.xsd")))
    finding = next(x for x in runtime_mapping["mappings"] if x["finding_id"] == "VDS-001")
    expect("VDS-001 unsupported profile only on strict profile resolution failure", finding["sdk_behavior"] == "unsupported_profile" and finding["activation_class"] == "profile_resolution_failure" and finding["required_precondition"] == "strict_profile_resolution_failed" and finding["result_effect"] == "emit_unsupported_profile")
    expect("VDS-001 runtime scope excludes V2.0 successor", len(finding["profile_scope"]) == 1 and finding["profile_scope"][0]["version"] == "V1.0" and finding["profile_scope"][0]["authority"] == "unresolved" and finding["profile_scope"][0]["xsd_profile"] is None)
    expect("VDS-001 runtime mapping remains reviewed not implemented", finding["implementation_state"] == "reviewed_not_implemented")

    # VLS-001: a service version is not interchangeable with the IBIS-IP base version.
    vls = "VideoLiveService"
    unresolved = overrides.get("unresolved_strict_xsd_profiles", [])
    expect("VLS-001 V1.0 strict profile explicitly unresolved", sum(x.get("service_name") == vls and x.get("document_version") == "1.0" for x in unresolved) == 1)
    expect("VLS-001 V2.0 not marked unresolved", not any(x.get("service_name") == vls and x.get("document_version") == "2.0" for x in unresolved))
    expect("VLS-001 no V1.0 document-to-schema substitution", not any(x.get("service_name") == vls and x.get("document_version") == "1.0" for x in doc_routes))
    expect("VLS-001 no V1.0 alias", not any(x.get("public_service_name") == vls and x.get("service_version") == "1.0" for x in aliases))
    for key in ("legacy_root_profiles", "official_historical_backfills", "candidate_gates", "integration_only_gates", "non_xsd_routes"):
        expect(f"VLS-001 no invented V1.0 route in {key}", not any(x.get("service_name") == vls and x.get("service_version") == "1.0" for x in overrides.get(key, [])))
    roots = load_json("root_schema_authority_v0.1.json")["classes"]
    expect("VLS-001 V2.0 exact service file in official authority inventory", "IBIS-IP_VideoLiveService_V2.0.xsd" in roots["official"])
    expect("VLS-001 no V1.0 service root", not any("videoliveservice_v1.0" in p.name.lower() for p in ROOT.glob("*.xsd")))
    finding = next(x for x in runtime_mapping["mappings"] if x["finding_id"] == "VLS-001")
    expect("VLS-001 unsupported profile only on strict profile resolution failure", finding["sdk_behavior"] == "unsupported_profile" and finding["activation_class"] == "profile_resolution_failure" and finding["required_precondition"] == "strict_profile_resolution_failed" and finding["result_effect"] == "emit_unsupported_profile")
    expect("VLS-001 runtime scope excludes V2.0 successor", len(finding["profile_scope"]) == 1 and finding["profile_scope"][0]["version"] == "V1.0" and finding["profile_scope"][0]["authority"] == "unresolved" and finding["profile_scope"][0]["xsd_profile"] is None)
    expect("VLS-001 runtime mapping remains reviewed not implemented", finding["implementation_state"] == "reviewed_not_implemented")

    # VRS-009: bibliography typos must not introduce V1.1 service profiles.
    for service in (vls, vds):
        token = f"{service}_V1.1".lower()
        expect(f"VRS-009 {service} no V1.1 root XSD", not any(token in p.name.lower() for p in ROOT.glob("*.xsd")))
        expect(f"VRS-009 {service} no V1.1 root authority", not any(token in name.lower() for names in roots.values() for name in names))
        for key, entries in overrides.items():
            if not isinstance(entries, list):
                continue
            expect(f"VRS-009 {service} no V1.1 route in {key}", not any(
                (entry.get("service_name") == service or entry.get("public_service_name") == service or entry.get("schema_filename_token") == service)
                and any(str(entry.get(field, "")).lower().removeprefix("v") == "1.1" for field in ("service_version", "document_version", "schema_version"))
                for entry in entries
            ))
    expect("VRS-009 has no runtime mapping", not any(x["finding_id"] == "VRS-009" for x in runtime_mapping["mappings"]))

    # VRS-001: strict V1.0 authority cannot be invented from later official/candidate versions.
    vrs = "VideoRecordingService"
    expect("VRS-001 V1.0 strict profile explicitly unresolved", sum(x.get("service_name") == vrs and x.get("document_version") == "1.0" for x in unresolved) == 1)
    expect("VRS-001 V2.0 not marked unresolved", not any(x.get("service_name") == vrs and x.get("document_version") == "2.0" for x in unresolved))
    expect("VRS-001 no V1.0 document-to-schema substitution", not any(x.get("service_name") == vrs and x.get("document_version") == "1.0" for x in doc_routes))
    expect("VRS-001 no V1.0 alias", not any(x.get("public_service_name") == vrs and x.get("service_version") == "1.0" for x in aliases))
    for key in ("legacy_root_profiles", "official_historical_backfills", "candidate_gates", "integration_only_gates", "non_xsd_routes"):
        expect(f"VRS-001 no invented V1.0 route in {key}", not any(x.get("service_name") == vrs and x.get("service_version") == "1.0" for x in overrides.get(key, [])))
    expect("VRS-001 V2.0 exact service file in official authority inventory", "IBIS-IP_VideoRecordingService_V2.0.xsd" in roots["official"])
    expect("VRS-001 no V1.0 service root", not any("videorecordingservice_v1.0" in p.name.lower() for p in ROOT.glob("*.xsd")))
    expect("VRS-001 V2.4 candidate is not official or a V1.0 substitute", "IBIS-IP_VideoRecordingService_V2.4.xsd" in roots["candidate"] and "IBIS-IP_VideoRecordingService_V2.4.xsd" not in roots["official"])
    expect("VRS-001 V2.4 candidate route requires explicit opt-in", sum(x.get("service_name") == vrs and x.get("service_version") == "2.4" and x.get("authority") == "candidate" and x.get("explicit_opt_in_required") is True for x in overrides.get("candidate_gates", [])) == 1)
    finding = next(x for x in runtime_mapping["mappings"] if x["finding_id"] == "VRS-001")
    expect("VRS-001 unsupported profile only on strict profile resolution failure", finding["sdk_behavior"] == "unsupported_profile" and finding["activation_class"] == "profile_resolution_failure" and finding["required_precondition"] == "strict_profile_resolution_failed" and finding["result_effect"] == "emit_unsupported_profile")
    expect("VRS-001 runtime scope excludes V2.0 and V2.4 successors", len(finding["profile_scope"]) == 1 and finding["profile_scope"][0]["version"] == "V1.0" and finding["profile_scope"][0]["authority"] == "unresolved" and finding["profile_scope"][0]["xsd_profile"] is None)
    expect("VRS-001 runtime mapping remains reviewed not implemented", finding["implementation_state"] == "reviewed_not_implemented")

    # VRS-002: explicit candidate authority and exact dependency graph are independent.
    vrs24 = "IBIS-IP_VideoRecordingService_V2.4.xsd"
    vrs24_gate = [x for x in overrides.get("candidate_gates", []) if x.get("service_name") == vrs and x.get("service_version") == "2.4"]
    expect("VRS-002 exact candidate route and upstream provenance", len(vrs24_gate) == 1 and vrs24_gate[0]["schema"] == vrs24 and vrs24_gate[0]["source"] == "open upstream VDVde/VDV301 PR #27" and vrs24_gate[0]["authority"] == "candidate" and vrs24_gate[0]["explicit_opt_in_required"] is True)
    expect("VRS-002 candidate root not official or integration-only", vrs24 in roots["candidate"] and vrs24 not in roots["official"] and vrs24 not in roots["integration"])
    expect("VRS-002 no V2.4 document-to-schema substitution", not any(x.get("service_name") == vrs and x.get("document_version") == "2.4" for x in doc_routes))
    expect("VRS-002 no V2.4 alias", not any(x.get("public_service_name") == vrs and x.get("service_version") == "2.4" for x in aliases))
    for key in ("legacy_root_profiles", "official_historical_backfills", "integration_only_gates", "non_xsd_routes"):
        expect(f"VRS-002 no invented V2.4 route in {key}", not any(x.get("service_name") == vrs and x.get("service_version") == "2.4" for x in overrides.get(key, [])))
    def direct_includes(filename):
        return sorted(x.get("schemaLocation") for x in ET.parse(ROOT / filename).getroot().findall(f"{{{XS_NS}}}include"))
    expect("VRS-002 exact V2.0 direct dependencies", direct_includes(vrs24) == ["IBIS-IP_Enumerations_V2.0.xsd", "IBIS-IP_common_V2.0.xsd"])
    expect("VRS-002 exact transitive dependency closure", direct_includes("IBIS-IP_common_V2.0.xsd") == ["IBIS-IP_Enumerations_V2.0.xsd"] and direct_includes("IBIS-IP_Enumerations_V2.0.xsd") == [])
    expect("VRS-002 dependency authority stays official V2.0", all(x in roots["official"] for x in ["IBIS-IP_common_V2.0.xsd", "IBIS-IP_Enumerations_V2.0.xsd"]))
    finding = next(x for x in runtime_mapping["mappings"] if x["finding_id"] == "VRS-002")
    expect("VRS-002 unsupported profile only on strict profile resolution failure", finding["sdk_behavior"] == "unsupported_profile" and finding["activation_class"] == "profile_resolution_failure" and finding["required_precondition"] == "strict_profile_resolution_failed" and finding["result_effect"] == "emit_unsupported_profile")
    expect("VRS-002 official and candidate scope remain distinct", {(x["version"], x["authority"], x["xsd_profile"]) for x in finding["profile_scope"]} == {("V2.4 official documentation", "unresolved", None), ("V2.4 candidate/integration", "candidate_integration", vrs24)})
    expect("VRS-002 runtime mapping remains reviewed not implemented", finding["implementation_state"] == "reviewed_not_implemented")

    op_overrides = overrides.get("operation_context_overrides", [])
    expect("TSM-002 override is present", any(x.get("finding") == "TSM-002" for x in op_overrides))
    expect("TSD-003 contextual overrides are present", sum(1 for x in op_overrides if x.get("finding") == "TSD-003") == 2)

    # Parse all root XSDs and ensure every direct include resolves in the stored superbranch.
    xsd_files = sorted(ROOT.glob("*.xsd"))
    expect("root XSD inventory is non-empty", bool(xsd_files))
    include_count = 0
    for path in xsd_files:
        tree = ET.parse(path)
        root = tree.getroot()
        for include in root.findall(f"{{{XS_NS}}}include"):
            location = include.get("schemaLocation")
            if not location:
                continue
            include_count += 1
            target = path.parent / location
            expect(f"include resolves: {path.name} -> {location}", target.is_file())
    expect("at least one XSD include was checked", include_count > 0)

    # Candidate Common/Enums V2.4 must be recognized because candidate service profiles may depend on them.
    candidate_dependencies = {x["schema"] for x in overrides.get("candidate_dependency_resources", [])}
    expect("Common V2.4 candidate dependency classified", "IBIS-IP_common_V2.4.xsd" in candidate_dependencies)
    expect("Enumerations V2.4 candidate dependency classified", "IBIS-IP_Enumerations_V2.4.xsd" in candidate_dependencies)

    print(f"PASSED: SDK manifest v0.1 self-test; root_xsds={len(xsd_files)} includes_checked={include_count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
