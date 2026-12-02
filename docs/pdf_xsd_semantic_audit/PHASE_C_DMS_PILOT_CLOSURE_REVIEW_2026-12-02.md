# Phase C — DMS pilot cross-version closure review

Date 2026-12-02. Block PHASE-C-DMS-PILOT-CLOSURE-13. Parent c059d868325357bb979781f1540ce1ce6d9a3793, final schema 46910842086 and depth-2 handoff 46910842100 SUCCESS. ai-mem PR #636 / F-20261202-323 merged, readback verified. Canonical roadmap SDK_AUDIT_COMPLETION_ROADMAP_2026-09-21.md § Phase C: stable pilot schema/gate before all supported services, no manufacturer-conformance release with unresolved obligations. This is a review/maintenance block, not final pilot acceptance.

## Cross-version assessment

Exact manifest readback:
| Profile | Authority | Mandatory | Conditional | Optional | Unresolved |
| --- | --- | ---: | ---: | ---: | ---: |
| 1.0 | official | 5 | 17 | 0 | 3 |
| 2.0 | official | 5 | 17 | 0 | 3 |
| 2.1 | official | 5 | 35 | 0 | 2 |
| 2.2 | official | 3 | 28 | 2 | 1 |
| 2.3 | integration | 0 | 0 | 0 | 34 |
| 2.4 | candidate | 3 | 28 | 2 | 1 |
| total | | 21 | 125 | 4 | 44 |

Six inventories (five published, one structural); 194 rows, 160 documentary normative reviews, 150 terminal. Ten unresolved after review: RestartDevice V1.0/V2.0, DeactivateDevice and RestartService each V1.0/V2.0/V2.1, GetDeviceConfiguration V2.2/V2.4. V2.3 34 authority-gap rows not a normative review. Do not waive. Mandatory service presence not per-operation mandate. V2.4 candidate remains non-official; no automatic/live invocation or manufacturer-release readiness. 192 historical findings unchanged. Existing source reviews cited by the matrix; no fresh original PDF visual inspection or XML tests in this block.

## Condition evaluator hardening

Read existing test-only condition_truth implementation. Python bool is int subclass: equality could erroneously interpret 1 as true and 0 as false. Invalidly typed facts now yield unknown rather than confirmation or false; unknown survives negation. This is not a production evaluator. Existing 109 manifest mutation controls retained. 125 support expressions plus 29 provider/controller duties: 154 distinct Boolean-leaf expressions (29 with 1 leaf, 121 with 2, two with 3, two with 4). Existing generic checks did not exhaustively enumerate nested directional conditions; two FinalizeUpdate duties have nested conjunction/disjunction. New independent Boolean completion oracle applies only to current distinct Boolean leaves; no general claim for repeated-variable or arbitrary future expressions. For all partial assignments, evaluate each Boolean completion and require agreement with tri-state evaluator. Exercise absent facts, explicit null, and numeric/string wrong-type replacements at unknown positions; 1392 partial, 1392 explicit-null, 4100 malformed evidence combinations expected. Additional typed/negation assertions. Actual CI counts pending.

## Transfer limitations and next review

1. Current JSON/schema/checker intentionally pin DMS-only profiles, inventories and source contexts. Not yet a service-generic implementation; do not extend by weakening constants or reusing DMS source authority. Preserve DMS regression and establish independent profile-specific validator boundaries before next service.
2. Legacy contextual fact names (device_id_automatic_assignment_unavailable, configured_further_service_assigned_to_this_device, system_management_startup_context_confirmed, target_service_managed_by_this_device) lack explicit provider/profile path prefix. Their reviewed contextual meaning stays intact. Future evidence ingestion must scope every fact to exact provider, service, profile and applicable job/target service where required; no global Boolean store. This is a design constraint for later execution, not a normative reclassification.
3. confirmed_support peers must be backed by independently observed or otherwise authoritative support evidence; do not recursively turn inferred conditional obligations into evidence of peer support. Current test-only evaluator receives abstract facts, cannot authenticate evidence, resolve provider identity or authorize execution. Separate provider capability, directional invocation, transport/error context, payload validation and safety.
4. RestartDevice V2.1/V2.2 explicit_opt_in_required vs V2.4 prohibited_automatic: all automatic_probe_allowed false. Difference does not itself permit execution; harmonize future safety semantics independently of normative obligations. V2.4 missing initial ID/timestamp remains a separate unresolved workflow ambiguity.
5. The roadmap requires terminal obligation states for all supported services before manufacturer-conformance release. The pilot can stabilize with explicit unresolved items, not declare manufacturer conformance ready. No new external VDV contact or upstream changes authorized.

## Gate status

Test-only validator hardening and this report are substantive changes; CURRENT_STATE is gate_pending. No matrix, schema, XSD, SDK summary or historical finding changes. Verify full gate and depth-2 handoff before terminal completion. Preserve existing negative controls and report actual exhaustive coverage, not predicted success.
