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


## Verified condition-hardening gate (2026-12-03)

Exact substantive HEAD be4475f8314452e733658b8345ecdad5cd79391f. Schema 46964496718 SUCCESS, depth-2 handoff 46964496714 SUCCESS. Downloaded archive 15652495186: 98399 bytes; SHA256 3498358603024ef1ab75437663b82343fbc3f89aca3be7f59f6c715979ddf263 matches GitHub metadata; all ZIP CRCs valid. Independent local CSV parse: 26 check rows, all exit_code=0; 26 status files, all 0. service_operation_obligations_v0_1.log has 6870 OK lines including 109 rejected negative controls. Confirmed explicit PASS summary: 154 expressions, 1392 partial assignments, 1392 explicit-null assignments, 4100 malformed evidence replacements = 6884 evaluated combinations; 4 additional typed/negation assertions. This is condition-test coverage, not 6884 XML or device tests. Root/SDK, historical 192-finding and boundary regressions all passed. No new raw PDF review in this transfer step.

## Cross-service coverage scope — derived, not another authority

Read actual generated schema_profile_inventory_v0.1.json from that verified ZIP; SHA256 60106bc115994ea1b2516ae9cd48dc56bedff3adecf6a9377fc6ce0c3f1769ef. Generated 50 root XSD resources (41 official, 7 candidate, 2 integration), 39 XSD service profiles across 21 service names (32 official, 5 candidate, 2 integration); 6 DMS profiles already inventoried (4 official, 1 candidate, 1 integration). Remaining 33 XSD service profiles across 20 service names (28 official, 4 candidate, 1 integration). 6/39 is inventory coverage only, not percentage of completed Phase C obligations or manufacturer conformance. The generated profile inventory, not this snapshot, supplies future profile coverage.

Separate coverage categories:
- Four non-XSD profiles: HTMLDisplayService 2.1/2.2/2.2a and TimeService 1.0; use respective discovery/HTTP/protocol evidence, no invented XML roots.
- Four unresolved strict XSD document profiles: CustomerInformationService 1.1, VideoLiveService 1.0, VideoRecordingService 1.0, VideoDisplayService 1.0; preserve authority gap, do not silently substitute.
- TicketValidationService document 2.3 -> official schema 2.2 route is separate from the integration 2.3 XSD. Exact document/profile pairing is required; structural identity does not transfer normative duties.
- Three existing operation-context overrides: TSM-002 stale group vs corrected global GetTrainSetCompositionResponse; TSD-003 immediate subscription ACK vs subscription-data event for SubscribeTripRef and SubscribeTripInformation. These are explicit reasons not to derive inventory or operation roles from group names alone.

## Reusable model and extension design

Reviewed actual v0.1 schema and checker. Profile service is const DeviceManagementService; version-only allOf constraints require DMS-specific evidence/metadata, V2.3 integration gap and V2.4 candidate dependencies. Validator demands exact six DMS authority files, exact per-version original rows and XSD blob closures. Root envelope includes V2.0-specific dependency closure. Simply allowing another service string or appending versions would weaken checks or misapply DMS-specific rules. No schema broadening in this review.

Proposed next migration, to be implemented and gated only with the first independent new service:
1. Preserve exact DMS v0.1 document/schema/checker as regression baseline at immutable Git commit; migrate to a versioned canonical active envelope with shared definitions plus service/profile-dispatched specializations. No second active truth; maintain one canonical pointer in CURRENT_STATE and SDK, verify lossless existing 194-row/44-unresolved preservation and all 109 mutation checks plus new condition tests. No promotion or inheritance of normative authority.
2. Common invariants: explicit service and selected schema profile/version/authority; immutable schema dependency closure; documented publication identity/version and source-pin locators; unique operation plus interaction role within exact profile; separate structural linkage and normative support classification; separate response contexts; explicit unresolved/unsupported semantics and probe policy. Shared checker can validate shape, uniqueness, pins, counts, fail-closed policy and condition syntax/type; service validators independently prove actual operation set, role, sources, version boundary and duty. Reject unknown specialization rather than fall through to a permissive generic rule. Keep exact existing DMS source-specific assertions.
3. Condition evidence scope: bind each observation to provider/device, service identity, selected exact schema profile and applicable documented profile, session/time or job/target service where required; preserve original provenance/observation status. Legacy context-local fact names are not global facts. Evidence of supported operation must come from an independent authoritative observation, never from derived obligation state. Test same name/different provider, service, version, job, stale/conflicting observation and inferred peer as non-triggering. Typed tri-state evaluator remains test-only; no production evidence resolver or verdict engine in Phase C.
4. Distinguish immediate ACK, callback/event data, callback ACK, payload/root/type and transport. A service operation name is not necessarily a globally declared XML root. Do not create synthetic roots or aliases; document legitimate generic Common roots and exact selected dependency family. Unsupported enum existence is not an endpoint support declaration. Protocol/transport/harness failures and safety policy remain independent of provider duty.
5. Generated coverage from canonical SDK inventory, version-specific document routes, non-XSD scopes and unresolved authority entries must stay distinct. Deterministic generation/checks, one active source, manufacturer gate still blocked by unresolved supported profile obligations. Do not move to D/E execution implementation early.

## First transfer target: SystemMonitoringService V2.2 (review decision)

Selected because the generated inventory contains exactly one official SMS XSD profile, with two response-only group members/globals but four additional documented subscription operations via generic Common types in prior verified original evidence. This tests that the shared model does not assume DMS's 68 paired group members or service-qualified roots. Also tests role/authority separation: DMS and SMS may have the same operation names, but individual device state vs system aggregate are not interchangeable. This is a recommended next audit target, not a normative classification or new SMS inventory.

Re-fetched actual stored SMS blob d8d3011965fcf7c5c15ecd6f0d7e917a3f9e6d3c at exact review HEAD. Includes IBIS-IP_common_V2.2.xsd and IBIS-IP_Enumerations_V2.2.xsd, group contains only GetDeviceStatusResponse and GetServiceStatusResponse, both also globals. Existing original-source review SMS-001 (2026-11-27) identifies four Common roots and explicit PDF subscription/termination references; SMS-002 preserves wrong SystemStatus headings, not operation aliases. Exact official release provenance and dependency blobs in those reports; freshly verify in next block. Prior independent SMS original source pin 996f639a81cb91ad20a8e78b6213e7c85d41ff0ec42caba4208d6c4652b140f4 (847416 bytes), GC V2.2 96cf4a146e0c7bfc12eb21a5701d73ed3c570d7689c9f738450cc783206af051, Common V2.2 85168c2012e81a9a2186c98859f04f959d783b5e33b631104a1b90b29fceb203. Re-read historical source review reports, no fresh PDF/body inspection or normative support classification in this step. SMS-001 regression in current full gate passed. No claim that all six are mandatory or that generic roots determine endpoint names/ACKs. Next block must reopen actual original SMS pp9–12 and applicable conventions/Common, independently transcribe inventory and distinguish immediate and callback roles; then implement extension with positive/negative controls and DMS regression. Existing SMS-001/002, DRSMS22-004 and other findings remain unchanged.

## Review disposition

DMS pilot test-only model stabilized in first full gate; transfer design reviewed, no generic implementation yet. Preserve 194 rows / 160 normative review / 150 terminal / 44 unresolved (10 reviewed + 34 authority gap), 29 directional duties, V2.4 metadata ambiguity, 192 historical findings; 0 automatic/live probes, no manufacturer release. No matrix/schema/XSD/validator change in this transfer documentation commit. Full gate and depth-2 handoff required on new exact HEAD because report and SDK summary changed. On success terminal state and SDK summary ONLY, then final gates, independent archive verification and reviewed ai-mem milestone. Full Phase C remains open. No external VDV contact.
