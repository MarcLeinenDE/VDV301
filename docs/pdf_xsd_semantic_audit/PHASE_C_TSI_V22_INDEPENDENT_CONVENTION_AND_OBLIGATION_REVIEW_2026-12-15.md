# Phase C — TSI V2.2 independent convention and obligation review

2026-12-15, PHASE-C-TSI-V22-TRANSFER-41. Parent `0026abe0448fa96ab3fb3e89dba5175a09494347`. Interrupted visual review resumed after verifying actual depth-2 handoff49395929912/job152032386663 SUCCESS on exact parent. All statements below distinguish actual current visual pages from integrity-only pages, earlier accepted source review and selected XSD. No new profile accepted.

## Source and archive verification

Nine existing official render archives reopened locally, actual ZIP SHA256 matched prior evidence, CRC clean. Manifest source SHA/size/page count verified against pinned source identities; all 197 listed PNGs matched manifest SHA/size/dimensions, PIL verify and full decode. 20 actual visible pages inspected in this checkpoint (listed below); other 177 technical-only. No raw publisher PDF download or raw-PDF rehash, no OCR, no fresh exhaustive catalogue search. Artifact run associations retained from previous reviewed reports; not independently re-fetched for all nine here.

| Source | Artifact | PNGs | Actual ZIP SHA256 |
|---|---:|---:|---|
|Base2.0|16064305566|27|a1520f5c97e7abb920b7fc0ba27f5f20443a8fbd63564a4b93ec55f718bc7bab|
|Base2.0|16000190115|19|56ea004bb5ee82b7baab4f6ce17747ec1de818ed9d392749a526a9a28619b9ab|
|Base2.0|16025190365|11|1ca13b43668c6c6b73d7ce0d8fa4933b78614593133091fabb51fc55ab51e307|
|GC2.2|15686278354|33|9ef7bd2802feadebbe0235e778e440162e4fb231b04b81545b28ebfb008ee126|
|GC2.2|16107942303|36|a5c02e99993001e8c93e28d29fdae528c159d379528eab7e312861f7a777f15a|
|Common2.2|15459876490|6|a2ec6b33a141cb67edb25789d0e8a86c0e4bb3119ad1ae0cc5c3d4ebd01b136a|
|Common2.2|16105513914|29|004196c7ec100f4c0d50416a27ee9ce2a344d2bed73447d1aa0a7b1a56f1934a|
|Common05/2017|16342363242|20|ec56f7d4c3290cb2848d7f016d2f44b25fc6fcf4286f312e222de85bc37d5f0c|
|Common05/2017|16362474663|16|0c0868950ed08c882ae3e300cfcab422e350607c862a25d3df61284250afae58|

Pinned Base source VDV301-2_BASE_V2.0 fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37/2374295/115; GC VDV301-2_GC_V2.2 96cf4a146e0c7bfc12eb21a5701d73ed3c570d7689c9f738450cc783206af051/1562305/79; COMMON_V2.2 85168c2012e81a9a2186c98859f04f959d783b5e33b631104a1b90b29fceb203/1411558/55; COMMON_V1.0 (05/2017) a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf/892769/36.

| Visible page | PNG SHA256 |
|---|---|
|Base41|25f9d09db59b0e6f183a088a367a8137ca9bd76b3e29188531fb708da2acca52|
|Base47|39142ed9c0e11b98b7466fdc49b1f2712be22dcf330ba7da212abcc9f931901d|
|Base52|1862124c3005b1d9e60c5bfceb28412deb940f5e5bfbb1e9b1b6368beb772ac0|
|Base56|ac307b8e1e417a272a4e3b9466fa682eae2255806a10837e6e845638af5366d4|
|GC27|c2827edce6470e814a6f7a9a9ccff1f91ad8bb09a454a91896bb3b28c8277157|
|GC33|3661ad89276ec620b9013968180f8258e07bb88b883dec44859aa2476c389621|
|GC35|47ec818d7399b44a5b5a1c2805a2f1a98a0384adf0551f96c0f0f510baacb819|
|GC40|821c834ea64257d02849b4bfbb02166adbea08a6468161749af03e221f6981dc|
|GC42|e4e673dee635da18c3b4507962f3d5e1d05b912d2cbe880c9a4c4197aefbd74f|
|GC44|93bed0d9bb8d6ef197e9b4ae782561c0386ab7c84ec7f494ab2b2a54c9760275|
|GC45|5bdf2be89d8d91d2b1dadad5e64556310d1fec56ecc37cb1f6f20dccf23b7fdc|
|GC47|7a858868f8359055c11def1a6629dc26e503c10d08db65fa7fd65fb339c80368|
|GC48|d5db3150acefed91e49a6c0e9a526a6ebe074d014c2c788362210df5a05eaa74|
|GC49|4b9c74a097cbea12cceea53112b520614239f9a4674cd232c8d18e3441ab78de|
|GC50|c593a9779662153b164f4e9dcbe190eca30cb43273c695f4f100f8fe728f3ae5|
|GC51|79f2b6ae099d87342cea48389f76eefff75d227c3154661a6824d590c957115b|
|Common2.2 32|f7f2bb7b38b0c29b9a4812820ee672df961467a2f78d6ce0abb62a37aa1f61f5|
|Common2.2 34|b68fec0dfd2463e912a39b191a50e7fb2ed7fe36f3c0146afa3dd2d08d55c6da|
|Common05/2017 20|7bfa01dfb7a860f9e37311d3b212383dd91fbac74541980be69d88bbea86ee2b|
|Common05/2017 22|de535fb351244e7bf9b08ee48ab5effd71863707ffa70270688fa86bd2105c74|

## Independent duty decisions

Actual Base41 §§4.1.1.1–2 and GC35/44–45 §§4.1–4.1.1.2: no data means GET, submitted data POST. Base47 §4.1.2.1.4 and GC47 §4.1.2.1.3 require a means to terminate an established subscription; GC47 preceding continuation describes change notification. Base52 and GC40/48–49 §4.1.3: Get implies Subscribe OR Unsubscribe; each Subscribe or Unsubscribe implies both other family members. GC49 §4.1.4 differentiates current data Get without parameters from parameterized Retrieve. Apply to ordinary composition family, not the TSD special parameterized families. No evidence that this service is an exception to ordinary family conventions. Do not equate existence in document with actual provider support; independent evidence for same provider/profile/family, role and applicability. General group rules do not prove an independent universal baseline given TrainSet §3 partial implementation, §4 alternatives and §9.1.4 coach-network usage (prior accepted visual reports). Review each independently:
- GetTrainSetComposition: GET without request body, current composition response; positive role/function description, universal independent support duty UNRESOLVED. Passive observation only under existing safety rules.
- SubscribeTrainSetComposition: POST generic subscription request; notification after establishment on changes, ordinary family relation; independent support duty UNRESOLVED; explicit opt-in required, no automatic probe.
- UnsubscribeTrainSetComposition: POST generic termination request for corresponding established subscription; conditional termination obligation distinct from independent support duty UNRESOLVED; explicit opt-in required, no automatic probe.
Do not collapse any row to OPTIONAL or MANDATORY solely from partial implementation or positive functional text. Get alone is not by itself independent evidence of both peers; express disjunction, not two fabricated individual direct conditions. If independent support of either lifecycle member is established, corresponding same-family peers are required by the general clauses. Keep applicability and baseline unresolved, distinguish false/unknown/wrong-scope evidence from confirmed violation.

## Exact selected schema versus cited document

Re-fetched selected work XSD bytes and blob pins: TSI 7ab1f8f892bfcea2a8b8a055f07de92c143356f9; Common 468fee6d177e7185dbcd5d3f90cfb114e29e01ae; Enum 2a23b512379b18e8f122ac1272cef8229fb86283; prior upstream release closure verified in authority preparation. No new upstream fetch this checkpoint. TSI single service-global composition response and same-name local group member. No Get request or TSI-qualified lifecycle roots. Generic Common globals SubscribeRequest, SubscribeResponse, UnsubscribeRequest, UnsubscribeResponse and separate DataAcceptedResponse. Use actual generic roots and exact selected types for lifecycle, not historical type-only V2.1 binding. TSI response outer sequence SingleCoach 1..unbounded, inner sequence exact seven members, CoachType and CoupledSide optional, CoachState mandatory with four legal values. No additional error choice, range restriction or alias derived from annotations.
Common05/2017 actual p20 T51/52 and p22 T57/58: exclusive Active-or-OperationErrorMessage responses, no Heartbeat. Actual contemporary Common2.2 p32 §§2.55/56 T55/56: optional Active, Heartbeat, OperationErrorMessage; p34 §§2.61/62 T61/62: printed Active optional for Unsubscribe. Both request tables print Reply-Path while selected XSD exact ReplyPath (CE-025). Exact selected requests use mandatory Client-IP-Address, optional ReplyPort and ReplyPath. SubscribeResponse all three members optional in sequence, empty valid structurally but not evidence of useful data or establishment. UnsubscribeResponse mandatory Active then optional OperationErrorMessage (CE-024); no historical choice or optional-Active waiver. Reopened current TSD-006 registry: one documentation-only ID, two editions, 14 locators, lifecycle manifestation V2.2 only; current comparison reconfirms existing scope, no new ID or changed author-intent claim. Retain dated reference, no guessed replacement publication.

## Heartbeat, callback and error boundaries

Actual GC40/49 §4.1.3 optional subscription monitoring: service advertises interval at immediate confirmation; valid meaningful offered nonzero interval means latest corresponding subscription data by expiration. Absent or zero means not offered. Project-specific interval, resolution in seconds, no fixed cadence. Selected XSD Heartbeat wrapper mandatory Value xs:duration plus optional ErrorCode; distinguish lexical validity (including zero) from usable interval and confirmed establishment; no conversion from arbitrary duration to unconditional seconds schedule. No automatic renewal, no invented timing duty on unestablished subscription. No confirmed service-specific callback payload root or mandatory callback HTTP/XML receipt in inspected material; use distinct unresolved fields. Generic DataAcceptedResponse exists as a choice, not proof of TSI callback ACK. Do not make immediate SubscribeResponse the notification receipt or force a separate heartbeat telegram.
Base56 and GC42/50–51 §§4.3.2–4.4 separate network/HTTP error, XML request error and missing-data quality indication. General choice language conflicts with exact service-specific sequence and newer lifecycle sequences. Preserve unresolved cross-service attribution, do not manufacture error branch or formal exception. Selected ErrorCodeEnumeration includes OperationNotSupported. Only an exact valid correlated immediate lifecycle ACK carrying direct OperationErrorMessage/ErrorCode with this value establishes an explicit report of unsupported operation; no unique required representation, capability verdict, or standalone proof of nonconformance. Unsubscribe Active remains mandatory. No inference from HTTP status, timeout, false Active, free text, field-specific code or another provider's reply.

## Discovery

Actual GC27 (German) and GC33 (English) Table3: ver required, path optional but honored if supplied, multicast and sntp-server scoped to UDP and time service; English adds coachnumber for trainset IP network and deviceclass/deviceID mandatory from 2.2, German table omits those three rows (existing DISC-003). Do not apply trainset-specific coach suffix or coachnumber universally to coach-local TSI. Retain explicit EN deviceclass/deviceID language and conflict rather than silently deleting rows or manufacturing uniform multilingual rule. Prior TSI p23–24 and TrainSet §7 original review retained. No inferred port or service name alias, no discovery-based operation support claim.

## Next executable checkpoint

Stage standalone TSI V2.2 manifest/schema/validator with exact dependency pins, three reviewed unresolved independent operations and ordinary-family applicability; focused positive/negative controls for exact service and common root/type inventories, repeatable SingleCoach, field optionality/required order/enums, generic requests, both exact ACK sequences, Heartbeat wrapper lexical cases, unsupported-report correlation, separate DataAcceptedResponse and wrong-root/legacy controls; preserve distinction between schema validation and provider verdict. Keep catalog/family integration separate until standalone full gates and actual archive validated. No new instance tests executed in this checkpoint. No XSD, registry, runtime, workflow or dependency changes. Historical192, supplemental17 incl4 doc-only/0 implemented, catalog29/39,430 recorded/387 reviewed/163 terminal/267 unresolved, zero probes.
