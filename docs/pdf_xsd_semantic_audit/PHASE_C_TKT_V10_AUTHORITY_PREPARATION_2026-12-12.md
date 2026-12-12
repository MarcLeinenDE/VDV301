# Phase C — TicketingService V1.0: exact authority and source-review preparation

2026-12-12; PHASE-C-TKT-V10-TRANSFER-34. Parent b54f04a1ff386b97f6953d79049ed642588e4261. NLS/Location final schema48938241127 and handoff48938241123 both completed SUCCESS on exact parent, four Location V1.0 profiles accepted. AI-memory F-20261212-003 PR1092 squash merged d9324ff117a703f4b985370fed571c291cfd80d5, exact changed files read back; cleanup issue1093 (connector cannot delete branch). No new local hash of final NLS archive; substantive verified archive evidence remains in canonical state. No second continuation authority.

## Remaining exact profile inventory

Computed read-only difference: root_schema_authority_v0.1.json service files excluding Common/Enumerations, existing routing_overrides alias mapping (as consumed by generate_schema_profile_inventory_v0_1.py lines118–144), and catalog v0.2 profile IDs. 39 exact XSD profiles, all23 integrated IDs match,16 remaining. Non-XSD routes are separate and not counted here. Next choose first remaining official profile TicketingService V1.0, then reassess remaining sequence according to roadmap and actual authority. This ordering is a work decision, not a normative mandate.

- `xsd:TicketingService@1.0:official` — `IBIS-IP_TicketInformationService_V1.0.xsd`
- `xsd:TicketValidationService@2.1:official` — `IBIS-IP_TicketValidationService_V2.1.xsd`
- `xsd:TicketValidationService@2.2:official` — `IBIS-IP_TicketValidationService_V2.2.xsd`
- `xsd:TrainSetDataService@2.1:official` — `IBIS-IP_TrainSetDataService_V2.1.xsd`
- `xsd:TrainSetDataService@2.2:official` — `IBIS-IP_TrainSetDataService_V2.2.xsd`
- `xsd:TrainSetInformationService@2.1:official` — `IBIS-IP_TrainSetInformationService_V2.1.xsd`
- `xsd:TrainSetInformationService@2.2:official` — `IBIS-IP_TrainSetInformationService_V2.2.xsd`
- `xsd:TrainSetManagementService@2.1:official` — `IBIS-IP_TrainSetManagementService_V2.1.xsd`
- `xsd:TrainSetManagementService@2.2:official` — `IBIS-IP_TrainSetManagementService_V2.2.xsd`
- `xsd:VideoDisplayService@2.0:official` — `IBIS-IP_VideoDisplayService_V2.0.xsd`
- `xsd:VideoLiveService@2.0:official` — `IBIS-IP_VideoLiveService_V2.0.xsd`
- `xsd:VideoRecordingService@2.0:official` — `IBIS-IP_VideoRecordingService_V2.0.xsd`
- `xsd:AnalogRadioService@2.4:candidate` — `IBIS-IP_AnalogRadioService_V2.4.xsd`
- `xsd:TicketValidationService@2.4:candidate` — `IBIS-IP_TicketValidationService_V2.4.xsd`
- `xsd:VideoRecordingService@2.4:candidate` — `IBIS-IP_VideoRecordingService_V2.4.xsd`
- `xsd:TicketValidationService@2.3:integration` — `IBIS-IP_TicketValidationService_V2.3.xsd`

## Exact selected and historical authority

Selected `IBIS-IP_TicketInformationService_V1.0.xsd` blob 3fda66d872ab0d1c511247f13e715cf3ad56afe7, official root authority allowlist; fresh independent upstream fetches VDV-301-2.0/2.1/2.2/2.3 match exactly. Selected Common V1.0 blob194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c and Enumerations V1.0 bloba9bea5bc73003ed91ded8519db06c32c4067831d match fetched upstream2.0; exact include closure to be checked by module validator. Historical VDV-301-1.0 service blob017ca64666e25d757fc0cde1f1be817f06a743fc freshly fetched has no service-global elements; original exact umbrella IBIS_IP_V1.0.xsd blob41289eaed2674a169fdf77a10a2eff293c76d5c4 freshly fetched includes service file and declares seven corresponding roots and group. Reopened TKT-001/002 review and historical first pass; previously executed permanent exact aggregate regression retained, no fresh historical aggregate compile in this turn. Do not equate complete historical aggregate with isolated file, or declare whole-schema equivalence. Public profile ID `xsd:TicketingService@1.0:official` derived from existing alias metadata only. TicketInformationService filename token is not an XML root/type alias; actual dotted names unqualified. Strict historic revision routing remains separate, no resolver change or second profile credit.

Selected exact seven global element/type pairs, TicketingServiceGroup repeats them:
| Root | Type |
|---|---|
| TicketingService.SetRazziaRequest | TicketingService.SetRazziaRequestStructure |
| TicketingService.GetTariffInformationResponse | TicketingService.GetTariffInformationResponseStructure |
| TicketingService.RetrieveTariffInformationRequest | TicketingService.RetrieveTariffInformationRequestStructure |
| TicketingService.RetrieveTariffInformationResponse | TicketingService.GetTariffInformationResponseStructure |
| TicketingService.ValidateTicketRequest | TicketingService.ValidateTicketRequestStructure |
| TicketingService.ValidateTicketResponse | TicketingService.ValidateTicketResponseStructure |
| TicketingService.GetValidationResult | TicketingService.GetValidationResultResponseStructure |

Seven service globals are not seven operations. Historical source report identifies nine candidate documented operation concepts: SetRazzia, Get/Subscribe/UnsubscribeCurrentTariffInformation, RetrieveTariffInformation, ValidateTicket, Get/Subscribe/UnsubscribeValidationResult. No new inventory or duty credit yet; independently verify original active operation table and detail paragraphs. Distinguish shared request/immediate response/notification context, common DataAcceptedResponse for SetRazzia, no fabricated service-specific response root or callback ACK. SetRazzia and ValidateTicket potential side effects, no probes authorized. Reopened all nine TKT semantic registry summaries; existing TKT-001/002 packaging/identity,003 unsubscribe response type,004 ValidateTicket request label,005 validation-result type,006 tariff sequence,007 inner-table label,008 CardApplikationInformation spelling,009 TicketingSevice literals must remain scoped independently. Historical reviews only, no new body credit or new Finding ID. Actual selected tariff sequence DefaultLanguage then TimeStamp then TariffInformationGroup; selected optional application group and required CardDataValidation; verify all Common/Enum references and semantic/cardinality rules against pinned body, including number-of-blocks relation and external standard references only as established. No inferred financial/ticket validity, operation mandate, automatic write or unsupported-response rule.

## Source preparation

Registered TICKETING_V1.0 official DE 301-2-9, source pin SHA256 96241226c7a25b0384527dd3de5fcd9448c8e75f38bfb4ffd7b607680bfc6b43,627099 bytes, prior pin34771722424/artifact10322336797; prior review establishes 16 physical pages. Request initial physical pages1–8 via existing byte-pinned renderer, then9–16 and actual EN chapter9.11 body starting at p91 (determine end from rendered body; prior TKT-001/002 references EN91–92 and TKT-009 later tables). Review relevant Common V1.0 wrappers/groups/enums, general HTTP and subscription rules, cited external standards as applicable. Inspect revision marks and body rather than table directory. No fresh PDF visual review claimed here. Exact source acquisition is existing authorized workflow; no new dependencies, installations or live devices. Accepted23/39,380 recorded/337 reviewed/163 terminal/217 unresolved,86 groups,17 exclusions,5+2 unpaired Gets,3 UDP N/A,0 probes, historical192, supplemental8(6 executable/2 context)/0 implemented,77/115/0 runtime unchanged. No XSD/runtime modifications.
