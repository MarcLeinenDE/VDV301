# Phase C — TSM V2.1 exact authority preparation

2026-12-15, PHASE-C-TSM-V21-TRANSFER-42. Parent `e2e4b1cdbf8982308d18b123cbf26913f428a71d`. TSI V2.2 exact final schema49522489231/job152465371197 and depth-2 handoff49522489230/job152465371341 SUCCESS; actual logs inspected. Actual final ZIP16870760421 112977 bytes SHA256 851dbb57863f900238e74a0ca863c2c4e2f6bdf077d2b1367766e17fdcff2de4, CRC clean, 27 CSV rows exit_code0 and 27 status files zero. Archived DMS and catalog logs confirm accepted30 profiles/433 operations/390 reviewed/163 terminal/270 unresolved,13314 ordinary fixtures,125 family and123 catalog negatives, TSI22 42/25/42/11 and2 nontrigger controls. Reviewed private ai-mem PR1184 merged fd3a97c2d1c65598db36b6401aa0173032a5ac4d, F-20261215-001; targeted secret pattern scan and readback, self-review (not independent second reviewer), branch cleanup issue1185 pending. No automatic synchronization.

## Selected authority, separately verified

Canonical catalog has no TSM module. Eight exact file/ref combinations re-fetched: each work file on exact parent and upstream VDVde/VDV301 tag VDV-301-2.1, all SHA pairs match. All four in root_schema_authority_v0.1.json class official.

| Exact file | Git blob |
|---|---|
| IBIS-IP_TrainSetManagementService_V2.1.xsd | add9d1cb37e5759ff7a77855b239108d38373206 |
| IBIS-IP_TrainSetInformationService_V2.1.xsd | 897f373e31b76aa23d8bc206854b042524e4c102 |
| IBIS-IP_common_V2.0.xsd | 8608e3dcd665c197c34da7f6ec6af5a3758da164 |
| IBIS-IP_Enumerations_V2.0.xsd | 27e3c183b00381d959622d13c10543123af8eef6 |

TSM directly includes Common, Enum and TSI; TSI includes Common (commented include inert), Common includes Enum, Enum no include. Counted top-level element declarations with comment removal and depth scan, inspected exact TSM group. Five service-global elements and five same-name local group members:
- TrainSetManagementService.SetSlaveModeRequest: own structure, mandatory CoachNumberOfMaster IBIS-IP.string.
- TrainSetManagementService.SetSlaveModeResponse: DataAcceptedResponseStructure.
- TrainSetManagementService.SetNeutralModeRequest: own empty sequence (no parameter), not absent declaration.
- TrainSetManagementService.SetNeutralModeResponse: DataAcceptedResponseStructure.
- TrainSetManagementService.GetTrainSetComposition: exact historical response root, shared TrainSetInformationService.GetTrainSetCompositionResponseStructure; NOT a Get request or corrected response alias.

TSI includes one additional global TrainSetInformationService.GetTrainSetCompositionResponse and same-name local member. Common/Enum2.0 zero globals. Six global roots across closure are not the operation count. Shared type flat ordered sequence CoachType optional, CoachNumber, FrontCabin, RearCabin, CoachPositionInTrainSet, CoupledSide optional, CoachState; each max1. Enum CoupledSide None/A/B/A+B, CoachState Master/Slave/Neutral/Unknown. No V2.2 SingleCoach wrapper on historical profile; annotations do not impose extra XSD range. DataAcceptedResponseStructure exclusive choice DataAcceptedResponseData or OperationErrorMessage (IBIS-IP.string); DataAcceptedResponseDataStructure sequence required TimeStamp and DataAccepted, optional ErrorCode and ErrorInformation. Distinct from Common2.0 Subscribe/UnsubscribeResponseStructure choice Active or OperationErrorMessage and generic request types with mandatory Client-IP-Address and optional ReplyPort/ReplyPath. No lifecycle wire roots in this closure. No assumption of receipt binding, support or role-transition authorization from these types.

Reopened actual semantic registry TSM-001 confirmed V2.1 only (historical global name, both local/global same), TSM-002 and TSM-003 V2.2 only (local/global divergence and stale flat PDF diagram respectively); TSI-001 V2.1 shared flat-type limitation remains distinct. Reopened historical TSM-001 source-locator report (prior original p28/30 V2.1 and p29/31/51 V2.2 review and 8 closure blob checks; no new visual review claimed here). DRTRAINSET-002 CoupledSide optional in exact selected type, affected TSM V2.1 drawing per accepted evidence; confirm actual body in next checkpoint. No TSD-006 lifecycle mismatch imported into V2.1; previously verified V2.1 lifecycle comparison, same shared documentation identity. No new ID, scope/registry update or additional credit.

## Next checkpoint

Reopen actual pinned TRAINSET_V2.1 render archives and relevant Common/Base, verify hashes and visible relevant original body before assigning operations/independent duties and family applicability. Specifically check §5 role-transition conditions and commands, response bindings, discovery, actual subscription semantics, §7 trainset network and §9 reinitialization/persistence scope. Do not copy TSI conclusions wholesale. No new original PDF inspection or XML fixture run performed in this authority checkpoint; no new exhaustive external catalogue search. No XSD, SDK, validator, runtime, registry, workflow or dependency change; accepted30/39, historical192, supplemental17 incl4 documentation-only/0 implemented, zero probes. Evidence-only commit with gate_pending; exact depth-2 handoff required before advancing.
