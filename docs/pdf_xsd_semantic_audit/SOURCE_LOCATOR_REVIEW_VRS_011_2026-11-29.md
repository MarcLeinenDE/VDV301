# VRS-011 original-body and version-boundary review / Phase B closure candidate

Date: 2026-11-29. Starting terminal HEAD: 308ab5761d00fd3f24284fac42bbda8bbf62012d. Previous final schema/handoff gates 46319836615 / 46319836597 SUCCESS; ai-mem PR #522 merged. This report is evidence, not a second current-state authority. Canonical register and CURRENT_STATE govern continuation.

## Decision

VRS-011 confirmed_pdf_defect/confirmed, documentation_only, no_runtime_diagnostic, runtime_match not_applicable. V2.4 official p20-21 Table 3 contains wrong PauseRecordingRRM request description in shared response state structure. Table 2 outer choice, Table 3 state fields, p22 actual PauseInterval request and response reuse, p23 response reuse and p27 history disprove a second request type or alias. V1.0 and V2.0 flat response tables are unaffected predecessors for this exact role defect; VRS-003 and VRS-010 separate. Exact open PR #27 candidate confirms nested role but remains candidate-only. V1.0 executable authority unresolved. No XSD mutation, runtime matcher, routing change, or live behavior claim.

## Exact visual sources

All seven ZIP SHA-256 values match prior recorded artifact digests; ZIP CRC checks, manifest source SHA-256 and source size against canonical pins, and all 15 PNG SHA-256/size/dimensions passed. Interactive official-PDF screenshots returned cache miss; reused archived PyMuPDF renders. Nine pages visibly re-read: V1.0 pp43/45; V2.0 pp18/20; V2.4 pp20/21/22/23/27. Other six PNGs byte-checked only.

| Artifact | SHA-256 |
|---|---|
|15327658939|34952109a025b9d2c882b4f41f553f3ace8dd90bd71d9742107e7c894212a381|
|15328580056|40a3b1a9ca33f60f8bbb65571351eca1841f5782c5d2faef1378005db1674bcd|
|15328290662|1d0f9af49d80c4a36ae1f285e44cf9178e8f55431ea52f48e811a2f748ff9242|
|15322508013|04c6bcc992886ee0ad666948f6b2993ad0b516a6c449c4b5215c98ead3bb2960|
|15329928152|7b349618c0e32e0fe096c4730a4581f84ea2f6149249485c0f65fb6ca408e640|
|15330336257|99eb0650483bb35e6307b626ab4a10aac79105efc2eddd3ebc82d63aaf8a065a|
|15330206980|d862625c41e45acfe389adffab758f240a3f281eb45f60a6d9dd4ff9af510df6|

V1.0 pin 29d0bcb270fdab2119c4653296d4bca01e0f8b127eb9aaf393f66b2b34dcd390 (1227302 bytes); V2.0 fbe9e68e72de4e5450f562aa6a6117283a94f87a28bded0e05458670527b6c5f (941841 bytes); V2.4 d1a3cf36b4a9719ff8d233a84ade34ed7ff9c3dccb58f8a8688727d82a568a7b (1036423 bytes).

Actual Table 3 begins p20 in §2.5.1.2 Response and caption appears p21; the role cell is on p20. State mandatory, fill level and StartStopMode optional. V2.4 p22 §2.5.3.1 Table 6 is the actual PauseRecordingRRM request with PauseInterval; §2.5.3.2 refers back to response. p23 §2.5.6.2 GetVideoRecordingState refers to same response. V1.0 p43 Table 6 and V2.0 p18 Table 2 are flat response structures, without this new nested table. Corresponding request tables p45 Table 9 and p20 Table 5 independently confirm the PauseInterval role. No new catalog retrieval; reuse VRS-009 catalog scope. No later corrected publication established in that verified scope.

## XSD authority and disproof

Exact work-branch and official VDV-301-2.0 service blob 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7. Exact open/unmerged upstream PR #27 head 0aa728aab47a7f13b6f36da415581d51592c4ca7 service blob 07ff2c41731e63fd85b203e4b8e0186136caaaaf. Both dependency files checked at both refs: Common 8608e3dcd665c197c34da7f6ec6af5a3758da164 and Enumerations 27e3c183b00381d959622d13c10543123af8eef6. The candidate uses VideoRecordingStateResponseStructure / xs:choice / VideoRecordingState : VideoRecordingStateStructure. Six global response roots use that shared response type. Actual distinct PauseRecordingRRMRequest root uses historically spelled PauseRecordingRRMRequestStruture with PauseInterval, not the state type. No inferred executable alias or normalization. Existing VRS-003 compositor and VRS-005 request controls remain; no new XML-instance tests needed for this purely documentary role issue. No production XSD, resolver, semantic classification or runtime mapping changes.

## Phase B closure check

All four canonical registries' IDs compared in order with the 192-entry frozen semantic registry; unique IDs, 192 complete locators, 192 body verified, 192 version boundaries verified, zero remaining/partial/pending. Historical withdrawn/archived slots count as reviewed inventory, not confirmed defects. Phase A reviewed runtime mappings 78, not applicable 114, implemented 0 per unchanged SDK manifest. Full gate remains pending until CI and terminal handoff succeed. Next planned phase per SDK_AUDIT_COMPLETION_ROADMAP_2026-09-21.md: Phase C DeviceManagementService operation-obligation pilot. Exact source authority, operation support separate from payload structure and safe-probe policy; no manufacturer verdict for unresolved obligations; no side-effecting live probes. Phase C has not started. No final SDK release, remediation, or upstream work authorized by this milestone.
