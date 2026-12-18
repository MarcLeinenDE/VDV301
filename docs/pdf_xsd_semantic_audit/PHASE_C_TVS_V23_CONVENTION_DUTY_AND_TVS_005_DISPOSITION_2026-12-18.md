# Phase C — TVS V2.3 integration conventions, operation duty review and TVS-005 registration

2026-12-18; PHASE-C-TVS-V23-TRANSFER-49; parent cf3172807ea945075e395072ce45c18e0d7f7d7e, predecessor depth-2 handoff50245336079/job154967477489 SUCCESS exact head and actual log inspected. All 22 original TVS2.3 pages were already technically verified and visually reopened at the predecessor source review. No repeat credit. ai-mem current main8faa7620560549bcd15f886b69cf8aeb21491713; confirmed-TVS memory and sync-status read; workrepo authoritative, no memory mutation before milestone.

## Fresh convention evidence

Eight real convention ZIPs independently downloaded/rehashed against earlier actual reported digests; CRC clean, all190 PNG sizes/hashes/dimensions/full decode checked, manifests exact source pins, physical counts, URL and requested pages (GC2.3 pin run null per registered existing pin). Actual 40 distinct source-page pairs reopened as paired displayed-scale full images; not exhaustive reread of all archive pages. Prior evidence for other pages retained. No raw PDF locally; byte-pinned renderer attests exact original source.

|Source|Artifact|ZIP bytes|SHA256|PNG entries|
|---|---:|---:|---|---:|
|Base2.0|16025190365|1899225|1ca13b43668c6c6b73d7ce0d8fa4933b78614593133091fabb51fc55ab51e307|11|
|Base2.0|16022563629|2346923|d06639b6faa161b12b7ccf9a3c467c7c2a73c9867fc4a5d4cdc14d18df710e7e|12|
|Base2.0|16000190115|3944770|56ea004bb5ee82b7baab4f6ce17747ec1de818ed9d392749a526a9a28619b9ab|19|
|Common2.2|15459876490|1046421|a2ec6b33a141cb67edb25789d0e8a86c0e4bb3119ad1ae0cc5c3d4ebd01b136a|6|
|Common2.2|16105513914|4783028|004196c7ec100f4c0d50416a27ee9ce2a344d2bed73447d1aa0a7b1a56f1934a|29|
|GC2.2|15686278354|5857047|9ef7bd2802feadebbe0235e778e440162e4fb231b04b81545b28ebfb008ee126|33|
|GC2.3|16267100684|7057414|cfec9974c73e03604840af5f27cf10a9c52ffb35df31c6bb146c3ab8530bb1c3|40|
|GC2.3|16268386751|6611447|045691ba6a5aff6aabf96a7ba21884d68082f4a179b540cb091494fbc483690e|40|

- Base2.0 pin fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37/2374295 bytes/115 physical pages/33752224704. Explicit TVS p20 dated citation 02/2018, not replaced by later documents. Fresh pp41–42,46–48,52–55,58,60 (11).
- Common2.2 pin 85168c2012e81a9a2186c98859f04f959d783b5e33b631104a1b90b29fceb203/1411558 bytes/55 pages/33614504943. Exact selected dependency publication; not substituted for literal Common05/2017 citation. Fresh pp9–11,25,30–34,36–38,40–41 (14).
- GC2.2 pin 96cf4a146e0c7bfc12eb21a5701d73ed3c570d7689c9f738450cc783206af051/1562305 bytes/79 pages/33752224704. Fresh pp40,48–49 (3). Prior PHASE_C_TVS_V22_SOURCE_AND_OBLIGATION_REVIEW_2026-12-13.md retained.
- GC2.3 pin 4a59cb71d9559b9c197f39eccf17f38bd2dd315246f5020be3c8d0f45b639603/1057483 bytes/80 pages; pin 2026-08-28, run null. Contemporary comparison, not implicit substitution. Fresh pp35–36,40–41,48–50,55,60–61,64,68 (12). Earlier GC2.3 full review in CIS V2.3 reports. No new external-standard assertion.

Base pp41–42 and contemporary GC2.3 pp35–36: with data POST, without data GET. Base pp46–48 shows subscription notifications on change, separate termination and parameter-specific Retrieve, p52–53 Get vs Retrieve. Generic no-parameter list statement does not waive mandatory TripRef. Base p52 and both GC editions DE p40 and EN pp48–49 show direct Get -> Subscribe OR Unsubscribe; each S/U requires both others for same data. The conditional provider-support application remains separate: identical provider/profile/service/family/role/operation applicability evidence required; closure not observed support, all-false not compliance, unknown/conflict not absent. GC2.2/2.3 p40/49 optional heartbeat monitoring, offered nonzero interval means latest data by expiry; absent or zero means no monitoring offered. GC2.3 p41 DE continuation. No fixed interval, immediate initial callback or mandatory HTTP/XML acknowledgement inferred. Base pp54–55 and GC2.3 p50 distinguish state, network/transport errors, malformed-request response context and valid data-quality error codes. GC2.3 pp55/60 §5.2.1 DMS per device, pp60–61 §5.2.3 required/configured services and desired requests/subscriptions. Base pp58/60 functional configuration and separately addressable distinct tasks; no universal numeric TVS presence bound; several validators are consumers, not several identical providers. GC2.3 pp64/68 §6.1.3 grouping documentary, bold mandatory XML elements, -1:1 choice and optional -0:1, not negative cardinality or independent support.

## Exact selected schema and Common comparison

Working named TVS2.3 blob b17591c5b067254dd3e2260f3ef2acd2e18394a9 + Common2.2 468fee6d177e7185dbcd5d3f90cfb114e29e01ae + Enums2.2 2a23b512379b18e8f122ac1272cef8229fb86283 re-read. Separate official V2.2 route 5a4be2b2ba66860f035777ec0458dba0790880e1 proven in earlier authority report. Six direct globals and six identical group-local elements; four bodyless Gets, one typed Retrieve request (TripRef), five data/error choices, no service-specific subscription roots. Common2.2 defines generic request/response globals and DataAcceptedResponse; declaration alone does not demand callback root/ACK. Common pp9–11 T2/5/7/8/10/13 wrappers required Value and optional ErrorCode; Heartbeat is duration wrapper xs:duration. p32 T55/p34 T61 show Reply-Path while selected XSD ReplyPath (CE-025). Both generic requests Client-IP-Address1:1, ReplyPort/ReplyPath0:1. T56 SubscribeResponse Active/Heartbeat/error each0:1 sequence, not choice; empty structurally allowed by declaration, meaningful data recommendation separate. T62 PDF Active0:1 vs XSD required Active1:1, error0:1 (CE-024). No empty Unsubscribe or error-only bypass, no Heartbeat there. p38 T76 exact OperationNotSupported is an available correlated direct valid OperationErrorMessage/ErrorCode code, not universal unsupported encoding or proof of allowed omission. Negative Active, field-specific ErrorCode, free text, timeout or wrong-address HTTP404 not automatically unsupported.
p25 T31 LineRef required, other fields optional; p30 T51 StopInformation required StopIndex/StopRef/StopName1:*/DisplayContent1:*, optional FareZone0:*; p31 T54 StopSequence StopPoint2:*. p33 T58 TripRef and StopSequence required, other members optional, AdditionalTextMessage PDF0:* vs XSD0:1 CE-005. p40 T84/T85 disjoint RouteDeviation vs RouteDirection (TVS-002), T86 deleted SystemDocumentationService/SystemManagementService visibly struck out CE-004 nondefect. p37 T74 DoorOpenState four values; p41 T89 razzia/norazzia; T91 Air vs air CE-007. Explicit nine TVS Common chapter-reference targets and all15 occurrences previously independently checked and registered TVS-004; fresh exact Common2.2 actual named structures and wrong chapter targets reconfirmed without repeating literal05/2017 source review. Preserve all findings and separate official profile advisories, no inherited trigger on named integration. No fresh compile, instance tests, registry scope expansion or aliases for executable findings.

## Independent operation duty dispositions for module staging

TVS original pp8–13 (DE/EN) affirmative six functional requirements, 13 provided/supported operations, role separation and project-specific consumer example are positive evidence. Actual formal detail pp14–17 and history p18 distinguish stale StopPoint names from tariff stop, with no ShortHaul in this edition. The application-specific basic client example does not prove universal invocation or permission to omit other endpoints. Required functions/notifications do not determine exact universal independent operation-support predicate. TVS provider usually onboard unit; validator is consumer, DMS provided by each validator, TimeService distinct. Cannot infer a mandatory independent provider endpoint purely from an XML declaration or optionality from selection. All 13 independent dispositions UNRESOLVED (not permission to omit); retain conditional four triplets; 4 GET/9 POST. Four GET and Retrieve passive_only; eight lifecycle POST explicit_opt_in_required; automatic probes false. Literal inventory remains separately recorded, no alias. Formal locators:

|Operation|Page / section|Method|Independent duty|
|---|---|---|---|
|GetCurrentTariffStop (literal GetCurrentStopPoint)|14 §3.1 T1–2|GET|UNRESOLVED|
|SubscribeCurrentTariffStop (literal SubscribeCurrentStopPoint)|14 §3.2|POST|UNRESOLVED|
|UnsubscribeCurrentTariffStop (literal UnsubscribeCurrentStopPoint)|14 §3.3|POST|UNRESOLVED|
|GetRazzia|14–15 §3.4 T3–4|GET|UNRESOLVED|
|SubscribeRazzia|15 §3.5|POST|UNRESOLVED|
|UnsubscribeRazzia|15 §3.6|POST|UNRESOLVED|
|GetCurrentLine|15 §3.7 T5–6|GET|UNRESOLVED|
|SubscribeCurrentLine|16 §3.8|POST|UNRESOLVED|
|UnsubscribeCurrentLine|16 §3.9|POST|UNRESOLVED|
|GetVehicleData|16 §3.10 T7–8|GET|UNRESOLVED|
|SubscribeVehicleData|16 §3.11|POST|UNRESOLVED|
|UnsubscribeVehicleData|17 §3.12|POST|UNRESOLVED|
|RetrieveTripData|17 §3.13 T9–11|POST|UNRESOLVED|

## TVS-005: bounded documentation-only navigation defect

Independently reacquired/checked TVS2.1/2.2/2.4 archives and reused actual TVS2.3 local archive verified again; all four successful render run artifact IDs, actual byte sizes/digests match current GitHub run metadata. CRC clean, exact pins, all34 PNG lengths/hashes/dimensions/decode checked, 8 relevant original pages actually reopened in paired full-page images, no visible deletion marks on TripData table or entries. Total this block 12 archives /224 PNG technical entries /48 displayed source-page pairs. Actual body heading §3.13.2 and caption, not navigation or inferred numbering. Printed and physical pages agree.

|Source|Original run|Artifact|Bytes|SHA256|Actual p17 Table11|List|
|---|---:|---:|---:|---|---|---|
|TVS2.1|49123782410|16679914290|1472910|112ebb9cb66b3c34e17315f5c0cae114be78ee5e68b7a8a9fcfbb6c8a823e7fe|Present|p18 T11 present|
|TVS2.2|49127284362|16680709743|775619|1436000e7e3823a92211050ae824ad83114bdd30e8e4812e0b8983de9c092fb8|Present|p19 stops at T10|
|TVS2.3|49136731262|16685163867|798940|b22d9bb86f0c5c999d23458e24f2448e7ff4fe3636a53f8beae99506a0c30509|Present|p19 stops at T10|
|TVS2.4|49139842454|16686553635|964757|8fe7abe3143ae9d01c7dce7f690a933ab3551fc1a518ae394f44309704b16b56|Present|p19 T11 restored, T12/13 added|

All four pin identities match registered TVS versions, exact digests in finding locator fields. Actual matching Table11 present throughout; no alternate numbering or continuation can explain omission of explicit caption from two lists. Common bilingual heading and shared body, no separate language track. V2.1 nonaffected predecessor, first V2.2, last V2.3, V2.4 corrected successor. Registered dedicated TVS source catalogue covers these four, no fresh exhaustive catalogue search. Not claim that all captions are correct (stale T1/T2 handled separately). Semantic/source locator/version boundary/frozen provenance/revalidation 192 each, runtime77, supplemental13 and17 before mutation reviewed for TVS IDs and navigation claims; TVS-005 unused and independent of TVS-001 (XSD group omission), TVS-003 (old names), DRTVS21-004 (caption/prose residues) and TVS-004 (chapter reference mismatch). This is documentation_only, confirmed_pdf_defect, context_verified, no XML locator/test applicable, no runtime effect. Eight source locators, DE/EN diagnostic; only supplemental documentation lane. Accepted TVS profile remains pending, no profile credit. Historical192 unchanged; supplemental registration31 (11 executable,20 context including18 documentation), implemented0; must pass full gate and independent handoff before acceptance. Current catalog37/39,467 recorded/424 reviewed/169 terminal/298 unresolved, zero probes unchanged. No XSD, SDK/routing, runtime, device/live work or ai-mem mutation.

Next: full registration gate and exact artifact/log verification, then accept TVS-005 before dedicated V2.3 module/test staging. 
