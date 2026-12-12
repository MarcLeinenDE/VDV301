# Phase C — TicketingService V1.0: final targeted historical enumeration/reference review

2026-12-12; PHASE-C-TKT-V10-TRANSFER-34; parent 2079eab8787bf45ab8856d6caaf01c0450710d54. Source evidence and module preparation input only, not a catalog acceptance.

## Verified renderer and original images

Exact parent renderer48993950498 job150694636290 and handoff48993949349 completed SUCCESS. Actual artifact16625431408 downloaded again and independently verified, 858283 bytes, SHA256 4c3a127dfd9a323ffaa36f99b852751272ae769977076e1ed278e91118aec49b equals GitHub artifact digest; all eight ZIP entries CRC clean. Manifest VDV301-2_V1.0_EN official URL https://www.vdv.de/301-2ses.pdfx, SHA256 e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7,2403598 bytes,pin37895410420,135 physical pages,160dpi,1323x1871 px. All six PNGs matched manifest byte lengths/SHA256/dimensions, PIL verify and full pixel decode passed. Actual six individual images visually opened. Raw EN PDF not separately acquired locally; pinned renderer source evidence used.

| Page | PNG SHA256 | Bytes | Visible body |
|---|---|---:|---|
|114|b733ce90d6fbeb221c3a3786ee9268b3c30ecfb5885c15119c7c6c8f6ff327e1|197223|§12.3–7 T205–209 DeviceClass/DeviceState/Door enums, surrounding context only|
|115|dbaf32938a5534e169416f206e891e2aab1fe0b0d2fcfa1cb1a4bcdcf755dbb6|185939|§12.9 T211 ErrorCodeEnumeration (other adjacent tables visible)|
|116|7ca4f2e069b9356587091854e11006f0c64c268ab18615e20d1327e446eb6cf1|183099|§12.13 T215 GNSSTypeEnumeration, §12.14 T216 protocol version1.0|
|117|928ebd97d4e84267a13abae85011b317a04d6be39146848b580a07c7585898dd|196053|§12.19 T221 ServiceNameEnumeration, §12.20 T222 ServiceStateEnumeration, §12.22 T224 TicketRazziaInformationEnumeration, §12.23 T225 TicketValidationEnumeration|
|118|4348857647fcb81c1a3ad2a6bfb1904aa34c08e2d3fc146215104241b6b8ad53|50495|§12.24 T226 VehicleModeEnumeration|
|119|816be2823f2c719673c3ad8d2889977195b14c89f94a1f8442be0f17e3b8cb98|154414|§13 Referenzen, [7] EN1545|

No visible deletion markings in the target enum rows. Actual captions used, not inferred numbering or navigation JSON. Targeted relevant definitions reviewed; not an exhaustive audit of every unrelated enum on these pages.

## Exact comparison and disposition

Fresh branch enum read blob a9bea5bc73003ed91ded8519db06c32c4067831d. T211 seven ErrorCodeEnumeration tokens match exactly: DataEstimated, FaultData, NoScheduleDataAvailable, DeviceMissing, NoServiceResponse, ImportantDataNotAvailable, DataNotValid. T224 both razzia and norazzia exact. T225 notvalid and NoCard exact, printed Valid differs from selected valid. T215 Other vs other and T226 Air vs air confirm the same three known CE-007 case mismatches in EN January2014, independently of later standalone Common p27/29 T74/85/86. Preserve CE-007 identity, existing semantic/runtime scope and historical evidence, link this supplementary original-source context without new finding credit. No normalization/alias or XSD waiver. Earlier TKT-013 and E dispositions retained.

T221 contains TicketingService, present in selected enum; same table includes PassengerCountingService absent in selected V1.0, T222 includes starting absent in selected V1.0. These adjacent non-Ticketing observations already noted in historical German wrapper review and DR3012GC24-004 notes for PCS; preserve independently, not misclassify as Ticketing operation obligations, not claim full independent adjudication or discard. Revisit in relevant Common/PCS follow-up if required. No extrapolation to later enum profiles. Existing DRCOM10-009 unsignedInt cardinality and DRCOM20-001 historical wrapper scope retained.

p119 §13 reference [7] lists EN1545 Identification card systems without part, edition/year or clause; no specific KA release/code list in this reference section. The reference does not resolve E3. Preserve external code-domain uncertainty, do not infer valid status codes from unsignedInt range or replace historical sources with latest release. Existing E2 future semantic count/length requirement and unresolved ErrorCode handling retained. No new external acquisition, code-domain validation, or probe.

## Local exact selected-service controls

EV-158 artifact10336185560 CRC clean; extracted three later files and independently rehashed Git blobs (service3fda66d872ab0d1c511247f13e715cf3ad56afe7, Common194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c, enum a9bea5bc73003ed91ded8519db06c32c4067831d). Actual local lxml compile of exact selected service. Nine expected instance outcomes PASS: SetRazziaRequest razzia/norazzia valid, Razzia/other invalid; GetValidationResult valid/notvalid/NoCard valid, Valid/nocard invalid. No device requests. This is separate selected-profile control evidence, not a new permanent historical aggregate regression or new finding; prior 158 A–E permanent checks remain unchanged. No fresh full original compile claimed.

## Module preparation boundary

Next build independent service_operation_obligations_tkt_v10_v0.1 module/schema/validator under established catalog pattern (see NLS and JIS preparation/integration reports, reread exact module templates). Profile xsd:TicketingService@1.0:official, exact seven service global root/type pairs from authority report, nine documented operations from EN91–95 and DE7–12. Record GET GetCurrentTariffInformation/GetValidationResult, POST SetRazzia, Subscribe/UnsubscribeCurrentTariffInformation, RetrieveTariffInformation, ValidateTicket, Subscribe/UnsubscribeValidationResult. Exactly two documented same-data G/S/U families; conditional general relations, no Heartbeat in selected V1.0 generic responses, no family inferred for Retrieve/Set/Validate, no callback ACK mandate, no unconditional provider/operation duty or automatic probes. SetRazzia common DataAcceptedResponse, no fabricated service-specific global. Keep distinct Get/Retrieve roots sharing one type and historical aggregate routing. Existing TKT-001–009, TKT-010–013, CE-007/016/025 and relevant Common findings linked, preserve E1 ambiguity/E2 semantic/E3 external unresolved. Reuse prior exact authority and source evidence, independently validate module/root/obligation relationships before catalog integration. No module created in this commit.

Accepted23/39,380 recorded/337 reviewed/163 terminal/217 unresolved,86 groups,17 exclusions,5+2 unpaired Gets,3 UDP N/A,0 probes,historical192,supplemental12 (10 executable/2 context/0 implemented),77/115/0 runtime unchanged. No XSD, resolver, registry, runtime, workflow or ai-mem mutation.
