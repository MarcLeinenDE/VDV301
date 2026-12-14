# Phase C — TrainSetDataService V2.1: partial pinned original review

2026-12-14; PHASE-C-TSD-V21-TRANSFER-38; parent 44586f97b5323f519ca576631d4ea3ea0a1797ec. **Intermediate evidence only; gate pending.** No profile or operation credit.

## Continuity and exact-source verification

Actual work HEAD matched prior chat. Final TVS V2.2 schema run 49181011578 and handoff 49181011501 on parent 973805fc0444be58053b9d382b5ad88c12470922 verified SUCCESS. Current preparation HEAD render run 49184374464/job 151304451695 and handoff 49184374479 SUCCESS. ai-mem HEAD bad57637fc99234e37815198695704c18edcf11e is seven commits ahead of 138939034855a3764d5df462a09c4e12d04ada04, no behind commits or changed vdv301 project paths in comparison. Relevant TrainSet Memory and mandatory work/Memory policies reopened. No automatic synchronization or Memory write.

Official source TRAINSET_V2.1, VDV 301-2-14 05/2018: registry URL https://www.vdv.de/vdv-301-2-14-v2-1-sds-trainsetservices.pdfx, canonical pin SHA256 8eb53f2e960d125382e22d9c58dff8685c041001cf39a87ed4d12bb266bbe12e, 1708401 bytes, original pin evidence 33226637254. Render job verified original byte identity and 51 PDF pages; live web screenshot failed for requested pages, so use existing exact-byte fallback. Artifact 16705291962: downloaded ZIP SHA256 34cfb1082989dd7d98a7fef0f990a05f29bf1fa9e2b32542fc25ce63c8abce4e matches GitHub digest; CRC test PASS; render manifest source ID/URL/pin/size match registry, 36/36 PNG sizes, SHA256, dimensions and image integrity independently checked (160dpi, 1323x1871). No raw PDF is included in this archive; original-byte check was performed by runner, not independently rehashed locally. Navigation JSON is not body evidence. Visual review actually completed only on pp19–23 and33–38 (11 of 36); remaining images hash-checked only. No deletion marking identified in the inspected operation rows or technical text.

## Visible body: shared concept and service boundary

- p19 §3.1 German and p21 §3.1 English expressly permit implementation of subsets of services/operations. This is direct disproof of blanket mandatory classification solely from the operation table. Individual normative duty/condition still requires §6 purpose, examples, actual referenced conventions and exact profile review.
- p19/21 §3.2 separates composition (§4), OBU roles (§5), X-Y traffic (§6), coach assignment (§7), proxies (§8) and reinitialisation (§9). p20/22 §3.3: one master plus slave coaches, each OBU in coach and trainset networks; trainset-specific DNS-SD publication in trainset network, coach services local; proxies separate. p23 §4.1/4.2 TSI provides coach composition in coach network, alternative proprietary sources possible; not a TSD operation.
- p33 continuation of §6.2: master vehicle OBU provider (visible TrainSetDateService spelling in that sentence; §6.3 and §6.4 use TrainSetDataService). This spelling observation is not a new finding or alias; dedup and scope check pending. §6.3 DNS-SD cites VDV 301-2-0; §6.4 HTTP. §6.5 specifically extends subscriptions to parameterised Retrieve, two triples rather than Get. Unnumbered operation overview spans p33–34.

## Six documented operation contexts (not duty classifications)

| Operation | visible body | request type family | immediate response type |
|---|---|---|---|
| RetrieveTripRef | p34–35 §6.5.1 | TrainSetDataService.RetrieveTripRefRequestStructure | TrainSetDataService.RetrieveTripRefResponseStructure |
| SubscribeTripRef | p35–36 §6.5.2 | same RetrieveTripRefRequestStructure | SubscribeResponseStructure |
| UnsubscribeTripRef | p36 §6.5.3 | same RetrieveTripRefRequestStructure | UnsubscribeResponseStructure |
| RetrieveTripInformation | p36–37 §6.5.4 | TrainSetDataService.RetrieveTripInformationRequestStructure | TrainSetDataService.RetrieveTripInformationResponseStructure |
| SubscribeTripInformation | p37–38 §6.5.5 | same RetrieveTripInformationRequestStructure | SubscribeResponseStructure |
| UnsubscribeTripInformation | p38 §6.5.6 | same RetrieveTripInformationRequestStructure | UnsubscribeResponseStructure |

All six diagrams show request slave to master and immediate response master to slave. No callback delivery/ack body contract is established by these diagrams. p34 §6.5.1.1 uses coach number to determine position and select TripRef; p35 §6.5.1.2 returns TripRef. p36 §6.5.4 is the contrasting use case without separate data supply at slave; p36–37 §6.5.4.1/.2 show coach number and TripInformation respectively. p37 §6.5.4.2 and p36/38 lifecycle response subsections cite VDV 301-2-1 without edition there. Do not equate numbered position with printed CoachNumber string. No fabricated generic Get operation or transport callback ACK.

## Selected XSD check and historic boundary

Reopened exact working TSD file, four group-local and four global Retrieve declarations; requests CoachNumber IBIS-IP.string, responses TripRef IBIS-IP.NMTOKEN or TripInformationStructure. Prior official four-file closure remains as documented in authority preparation report; not newly compiled. Fresh selected Common V2.0 blob 8608e3dcd665c197c34da7f6ec6af5a3758da164 lines 867–892: lifecycle request types have Client-IP-Address required and ReplyPort/ReplyPath optional, no CoachNumber; immediate response types exclusive Active or OperationErrorMessage, no Heartbeat. TSD lifecycle request diagrams and prose reuse CoachNumber-only Retrieve types and generic ack types, no dedicated combined request/root. This reproduces the visible historical TSD-001 gap, not a new finding. Reopened SOURCE_LOCATOR_REVIEW_TSD_001_2026-11-28.md: V2.2 dedicated combined types are correction boundary, SUB-002 generic sparsity is distinct. EV109/EV160 historical test references reopened via report only; no fresh executable test or artifact validation claimed. Other historical cross-service findings still to reopen in full. No inference of absent HTTP operation, callback implementation, vendor fault, or normative duty from XSD shape.

## Next bounded step

Request remaining original pages 24–32 and46–51 on the same pin (15 pages, completes original render coverage); request uses existing workflow only, no changed code/dependency or new workflow. Verify new artifact and handoff at exact commit; reuse artifact 16705291962 for remaining visible review pp1–18 and39–45. Read original §4/5/6.1/6.2, examples and reference list to establish actual role conditions and cited editions; independently compare those conventions/Common with selected closure, distinguish exact six duties, immediate vs callback contexts and parameterised subscription gap. Reopen original evidence of SUB-002 and DRTRAINSET21-001/002/003 and EV109/EV160 as available, no duplicates. No operation/catalog status change, no new finding ID, no SDK or XSD mutation, no probe.

Accepted26/39; 415 recorded /372 reviewed /163 terminal /252 unresolved; 96 groups, 17 exclusions, 5+2 unpaired Gets, 3 UDP N/A, 0 probes; historical192, supplemental13, runtime77/115/0 unchanged from preparation report. Preserve canonical counts. Full schema gate and terminal handoff required before catalog closure.
