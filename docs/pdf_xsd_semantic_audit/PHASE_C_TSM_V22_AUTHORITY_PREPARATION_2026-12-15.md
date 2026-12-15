# Phase C — TSM V2.2 exact authority preparation

2026-12-15; PHASE-C-TSM-V22-TRANSFER-43. Parent 4cefbe9e3e7564bdb2b826becca8a206ebe57bf5; final schema49631667048/job152854146986 and independent depth-2 handoff49631667116/job152854148225 SUCCESS, actual logs read. ZIP16923292049 actual113812 bytes SHA256 e8fffd5e01128a81ef8565d9cf012a923f938b6fdd3c327c4286fc280eebec5f matches API digest, CRC clean, all27 CSV and27 status files zero. Reviewed private ai-mem PR1206 merged ebe0d3808c263a1a473b12e98a2321e7fd87dd8f; F-20261215-002, self-review and three-file readback, cleanup issue1207 pending. No automatic synchronization.

## Exact selected authority

Eight file/ref combinations re-fetched: each file on exact work parent and upstream VDVde/VDV301 tag VDV-301-2.2. All four SHA pairs equal and all four listed official in sdk_manifest/root_schema_authority_v0.1.json.

| File | Exact Git blob |
|---|---|
| IBIS-IP_TrainSetManagementService_V2.2.xsd | da9465d6683e3f7d54a546ab4a13739fb3c3e902 |
| IBIS-IP_TrainSetInformationService_V2.2.xsd | 7ab1f8f892bfcea2a8b8a055f07de92c143356f9 |
| IBIS-IP_common_V2.2.xsd | 468fee6d177e7185dbcd5d3f90cfb114e29e01ae |
| IBIS-IP_Enumerations_V2.2.xsd | 2a23b512379b18e8f122ac1272cef8229fb86283 |

TSM includes Common, Enumerations and TSI; TSI includes Common; Common includes Enumerations; Enumerations has no includes. TSM five service-global declarations and five local group members. SetSlaveModeRequest own type with required CoachNumberOfMaster; SetNeutralModeRequest own empty sequence; both response roots bind DataAcceptedResponseStructure, choice of DataAcceptedResponseData or OperationErrorMessage. V2.2 TSM global TrainSetManagementService.GetTrainSetCompositionResponse versus old local group TrainSetManagementService.GetTrainSetComposition, both bind same TSI shared response type. Shared type now SingleCoach 1..unbounded of SingleCoachInATrainSet (CoachType and CoupledSide optional, other five members required in sequence). TSI has distinct global response name. Common lifecycle structures independently inspected: SubscribeResponse optional Active/Heartbeat/OperationErrorMessage sequence, UnsubscribeResponse required Active plus optional OperationErrorMessage; requests mandatory Client-IP-Address and optional ReplyPort/ReplyPath. Wire role, generic roots, support duties and callback binding still require exact source scope review.

Reopened semantic registry and TSM-002/003 original-body evidence reports: TSM-001 historical V2.1 affected only; V2.2 corrected global name is correction evidence, not affected scope. TSM-002 V2.2 local/global mismatch remains separate, likely XSD defect, no universal rule requiring name equality. TSM-003 V2.2 stale flat illustration (prior p31), shared actual type SingleCoach (prior pp24–25). Existing TSD-006 shared dated Common reference identity includes TSM lifecycle manifestation per prior reconciliation report; no second finding. No new visual review, no new XML execution or findings changes in this checkpoint.

## Next checkpoint

Open exact byte-pinned TRAINSET_V2.2 source/render archives (SHA256 c1946694a1809933a9a4a23adff1c551effdb0a2fbc6a7f7f68faec0b0c7bd6e, 1744296 bytes), verify source/render metadata and actual visible body, check role transition, §5.5 operations, discovery, network/reinitialization and references; independently review applicable Base/GC/Common versions before obligations and family applicability. Do not copy V2.1 obligations or TSI evidence by analogy. Prior historical source evidence is not a new inspection. Two initial authority-registry path guesses returned 404; actual sdk_manifest path located and read. No XSD, SDK, runtime, registry, workflow or dependency change; accepted31/39, 438/395/166/272, historical192, supplemental17, zero probes. Evidence-only gate_pending commit; exact depth-2 handoff required before advancing.
