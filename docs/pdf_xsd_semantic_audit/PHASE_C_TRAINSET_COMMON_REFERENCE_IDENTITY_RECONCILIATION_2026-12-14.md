# TSD-006 — shared TrainSet dated Common reference identity reconciliation

2026-12-14; PHASE-C-TSI-V22-TRANSFER-41; exact parent 6972ddc3fa7f4b69c9e8bcbe0baf383409f99021. Exact preparation handoff49358927390/job151900301334 SUCCESS; actual log confirms 17 supplemental including4 documentation_only and self-contained handoff. Previous interrupted visual checkpoint recovered using existing exact pinned render archives. No new Finding ID.

## Evidence integrity and actual visual scope

Locally rechecked 14 exact previously recorded ZIPs (14922903550,15459876490,15686278354,16000190115,16025190365,16064305566,16105513914,16107942303,16342363242,16362474663,16705291962,16718622907,16720778011,16728817462), all 302 PNG entries: SHA256, byte size, dimensions, PIL verify and full decode, archive CRC and source pin/size/page-count metadata. All fourteen archive digests match those in PHASE_C_TSD_V22_COMMON_CONVENTION_AND_OBLIGATION_REVIEW_2026-12-14.md. Additional Base archive16022563629 separately passed internal CRC and 12 PNG integrity checks but is not part of this 14-archive evidence set and no new locator uses it. No raw PDF downloaded/rehashed; no OCR. Re-fetched direct run artifact listings for the seven needed TrainSet/Common archives: 14922903550/run45402521643, 16720778011/49222151330, 16718622907/49215472736, 16705291962/49184374464, 16342363242/48423523322, 16362474663/48467142256, 15459876490/46592328474. All match actual archive hashes and byte sizes. Individual artifact GET rejected by connector; use verified run listings instead. Prior registered source IDs and exact pins retained.

Actual newly reopened 15 pages (not all 302): TrainSet2.1 pp25,26,31,37,49; TrainSet2.2 pp26,32,39,52; Common05/2017 pp20–22; Common2.2 pp32,34; GC2.2 p49. No visible deletion marks on the relevant cited rows or clauses. The source registry labels Common_V1.0 language de; the actual technical tables opened are English, retain registered locator language and explicitly note visible body language. Shared technical EN TrainSet body, bilingual references.

| Source/page | actual PNG SHA256 |
|---|---|
|TrainSet2.1 p25|97fa46cf2e031e4cf2507b4566cd655e68af773fa15968b148670b4ad13f8a8f|
|TrainSet2.1 p31|1b3970fcbc07a742667bb952442c3f100175d3acadf4bf80d3f88dc405465177|
|TrainSet2.1 p37|6239cfc8a679eb9f595ceef12a2761b79a85cce82401f1c46b20fdd7b7d283f3|
|TrainSet2.1 p49|28652b6b373dc92ffe0f17f1550fdc598614575d3dd21b41d11f4d7b1560f494|
|TrainSet2.2 p26|8290e3247be455c330dfa75d0668cf7b75e8be16ebdfaec64e2f80309cfca14d|
|TrainSet2.2 p32|ba22f1d7cc042b40554585e11903275a2274904cc0a92a2dba4ebaa6909ec202|
|TrainSet2.2 p39|5ac36d005ddf30715423fa446ff1da1c13a928045b8cdac322ff157834885711|
|TrainSet2.2 p52|e5ddb9cc04d5e45ba29203e9e3c360e4a3318bb8505af1d863b29223b5d3c3c7|
|Common05/2017 p20|7bfa01dfb7a860f9e37311d3b212383dd91fbac74541980be69d88bbea86ee2b|
|Common05/2017 p21|b178e7bfe25f3375fa34cdb13c9acf333ad88eab1f224ca5968e1a694f88f427|
|Common05/2017 p22|de535fb351244e7bf9b08ee48ab5effd71863707ffa70270688fa86bd2105c74|
|Common2.2 p32|f7f2bb7b38b0c29b9a4812820ee672df961467a2f78d6ce0abb62a37aa1f61f5|
|Common2.2 p34|b68fec0dfd2463e912a39b191a50e7fb2ed7fe36f3c0146afa3dd2d08d55c6da|
|GC2.2 p49|4b9c74a097cbea12cceea53112b520614239f9a4674cd232c8d18e3441ab78de|

TrainSet2.1 p26 was additionally opened as context (TSM purpose), not a lifecycle locator.

## Two manifestations, one shared reference identity

Original TSD-006 rechecked: actual TrainSet2.1 p37 §6.5.4.2 and TrainSet2.2 p39 §6.5.6.2 refer to VDV301-2-1 TripInformationStructure, embedded diagrams seconds. Both bibliographies p49/p52 explicitly date reference (2) 05/2017, Common p21 §1.54 T54 minutes. Original evidence and six source locators retained; later Common2.0 comparison from previous verified report retained. No unit conversion.

New manifestation: actual TrainSet2.2 p26 §§4.5.2–3 TSI and p32 §§5.5.4–5 TSM both refer to named generic SubscribeRequest/SubscribeResponse and UnsubscribeRequest/UnsubscribeResponse in VDV301-2-1; no chapter numbers, no stated compatibility subset, no separate date. Shared p52 bibliography is unchanged 05/2017. Exact cited Common p20 §§1.51–52 T51/52 and p22 §§1.57–58 T57/58: mandatory Client-IP-Address and optional ReplyPort/printed Reply-Path, exclusive Active or OperationErrorMessage choice for both responses; no Heartbeat. Contemporary Common2.2 p32 §§2.55–56 T55/56 and p34 §§2.61–62 T61/62: same request fields, Subscribe Active/Heartbeat/error all optional and meaningful-data recommendation, Unsubscribe non-exclusive Active/error members. Common2.2 PDF T62 Active0:1 remains separate CE-024 vs selected XSD Active1:1. CE-025 Reply-Path vs ReplyPath is unchanged. No claim that newer PDF is completely correct.

Exact work files re-fetched: TSI2.1 897f373e31b76aa23d8bc206854b042524e4c102, TSM2.1 add9d1cb37e5759ff7a77855b239108d38373206 both select Common2.0 8608e3dcd665c197c34da7f6ec6af5a3758da164 with both exclusive choices and no heartbeat; TSI2.2 7ab1f8f892bfcea2a8b8a055f07de92c143356f9, TSM2.2 da9465d6683e3f7d54a546ab4a13739fb3c3e902 both select Common2.2 468fee6d177e7185dbcd5d3f90cfb114e29e01ae with Subscribe sequence all optional and Unsubscribe sequence Active required, error optional. Prior exact upstream release-tag closure evidence retained. These exact XSD comparisons explain materiality, not an XSD defect or document-only claim to executable authority. No new XML instance test executed this checkpoint; earlier exact TSI2.1 and TSD2.2 tests retained. TSI2.2 module controls still required.

V2.1 p25 §§4.5.2–3 and p31 §§5.5.4–5 have same active generic wording but selected Common2.0 structure composition matches cited 05/2017; explicit nonaffected lifecycle comparator, not general publication acquittal. V2.1 still affected by TSD unit manifestation. V2.2 lifecycle manifestation first/last verified; no dedicated successor established in previously checked catalogue, no fresh exhaustive catalogue search, 2.3 unchanged closure not additional PDF. Strongest disproof: intentionally old reference or narrower subset could be meant; old date alone insufficient. The explicit delegation to described generic structures without any subset/exception cannot describe permitted nonexclusive new ACK and optional heartbeat. The demonstrated defect is document cross-reference incompatibility, not proof author intended any specific replacement publication. Do not silently substitute dates or convert payloads.

## Identity decision and registry update

Full 192 semantic, locator, body and boundary entries, frozen provenance192 (blob5234317290e094962b9cde9662af856fe1fec6d1), 77 runtime mappings, correction overlay3, both supplemental lanes13+4 searched for shared TrainSet dated-reference issue. TSD-006 is existing shared reference (2) identity: same publication locus p52, same incorrect description target, same documentation-only/no SDK effect. Expand **TSD-006** with explicitly delimited lifecycle manifestation and eight additional locators (two affected V2.2, two V2.1 comparison-only, four Common comparison tables); preserve all six historical locators, original claim text and publication scope. Service/operation label expanded to include the new manifestations; no new ID, no changed counts, original commit remains immutable. No duplicate TSD-006 per service or new progress credit. TVS-004 separate publication, DRCOM10-008 separate actual Common unit defect, CE-024/025 separate Common definition defects. TSD dedicated lifecycle structures not automatically included without independent body review. DRTRAINSET-001/002 and TSI-001/TSM-003 unchanged. Registry lane v0.2 remains documentation_only/context_verified; no XSD locators/executable authority in entry, no runtime, no probe.

GC2.2 p49 §4.1.3 supports conditional subscription monitoring only if actually offered interval: absent or zero means not offered; no universal requirement. §4.1.4 distinguishes ordinary Get from parameterized Retrieve. This corroborates earlier ordinary-family assessment but remaining exact TSI2.2 scope/transport, Base/GC body and TrainSet §§7–10 review still pending. Do not transfer duty, receipt or heartbeat automatically, no universal manufacturer verdict.

Next: verify exact full schema and depth-2 handoff gates for TSD-006 extension; check actual archive/logs and unchanged historical192, supplemental17 including4 documentation-only/0 implemented. Then finish independent TSI2.2 operation/ordinary-family review and stage executable module; no profile credit before gate. No XSD/runtime/dependency change.
