# Phase C — TicketValidationService V2.1: exact authority and source-review preparation

2026-12-13; PHASE-C-TVS-V21-TRANSFER-36. Parent 97e6062962a751ccda68a79bc5de00ccb7395606; final schema49018416518/handoff49018416520 both directly verified SUCCESS on exact parent. Substantive archive verification and counts preserved from accepted Ticketing block; no fresh archive download. AI-memory F-20261213-001 [PR1114](https://github.com/MarcLeinenDE/ai-mem/pull/1114) squash merged f4d729cd4efc0f5e9979d660dabb52a7a654c11e, readback verified; cleanup issue1115. No second continuation authority.

## Profile selection

Read-only difference of root authority service entries (excluding Common/Enumerations, existing TicketInformationService alias) and catalog v0.2 profile IDs: 39 exact XSD profiles, 24 transferred, 15 remaining. First remaining official profile in preceding documented sequence: xsd:TicketValidationService@2.1:official. Work-order decision, not a normative mandate. Subsequent official TVS V2.2, TrainSetData/Information/Management V2.1 and V2.2, VideoDisplay/Live/Recording V2.0; remaining candidate AnalogRadio V2.4, TVS V2.4, VRS V2.4, integration TVS V2.3. Separate non-XSD routes not counted. TVS V2.3 documentation routes to official V2.2; separate V2.3-named XSD integration only, V2.4 candidate. Do not inherit obligations or identifiers across these lanes.

## Exact official authority

Fresh independent GitHub fetches at parent and upstream VDVde/VDV301 tag VDV-301-2.1 match all three Git blobs:
- IBIS-IP_TicketValidationService_V2.1.xsd f6497e6469b82ee19b185c4de749d13a7ca60bed
- IBIS-IP_common_V1.0.xsd 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c
- IBIS-IP_Enumerations_V1.0.xsd a9bea5bc73003ed91ded8519db06c32c4067831d

Service includes Common and Enumerations V1.0 directly; Common includes same Enumerations. No later dependency substitution. Six service global roots, also repeated in TicketValidationServiceOperations group:
- TicketValidationService.GetCurrentStopPointResponse
- TicketValidationService.GetRazziaResponse
- TicketValidationService.GetCurrentLineResponse
- TicketValidationService.GetVehicleDataResponse
- TicketValidationService.RetrieveTripDataRequest
- TicketValidationService.RetrieveTripDataResponse

Six roots are structural inventory only, not six documented operations or support obligations. Reconcile actual language-specific tables and flows, generic subscription structures and callback direction separately. Reopened historical deep_read/TVS_V2.1.md and Memory TVS context. TVS-002 and DRTVS21-001–004 prior evidence retained; TVS-001 V2.4 and TVS-003 V2.2+ distinct scope. Older deep-read wording claiming SubscribeCurrentStopPoint in XSD group must be independently checked: fresh exact group contains the six roots above, no literal SubscribeCurrentStopPoint in its listed members; distinguish formal operation from XML group, do not silently rewrite old report. Historical EV112 retained; no fresh compile or test credit.

## Source preparation

Official registered source TVS_V2.1, VDV 301-2-16, DE/EN, https://www.vdv.de/301-2-16-sds-v2-1-ticketvalidation.pdfx. Exact registered SHA256 676c05d7615f2f2ce95ec4eb085428cb0c970a4226809566e8968200df69988d, 752652 bytes, pin run33248946083. Prior targeted render pages10–17 run33249247106 artifact9713821340; current run-artifacts lookup returned empty, no reuse or fresh visual claim. Request first physical pages1–8 through existing exact-byte fallback; inspect source hash/size, actual manifest and visible body including revision markings, then remaining physical pages through actual document end. Review both language tracks, actual operation tables and detail references and relevant pinned Common V1.0 and general convention authority. No fresh PDF body review in this preparation. No new dependency or workflow changes; existing approved renderer path only.

Accepted counts remain 24/39,389 recorded/346 reviewed/163 terminal/226 unresolved,88 groups,17 exclusions,5+2 unpaired Gets,3 UDP N/A,0 probes. Historical192, supplemental12 (10 executable/2 context/0 implemented),77/115/0 runtime unchanged. No XSD, runtime, live operation or manufacturer verdict.
