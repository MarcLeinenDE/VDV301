# Phase C — TVS V2.3: reference persistence and next correction boundary

2026-12-13; PHASE-C-TVS-V21-TRANSFER-36; parent bd1fd30a14f58f31228b032c209176d0191512ca. Render49136731262 and handoff49136731354 both SUCCESS directly verified at exact parent SHA.

## Actual archive verification

Downloaded GitHub artifact16685163867,798940 bytes. Independently computed SHA256 b22d9bb86f0c5c999d23458e24f2448e7ff4fe3636a53f8beae99506a0c30509 matches API digest, ZIP CRC clean,9 entries. Manifest TVS_V2.3, official URL https://www.vdv.de/301-2-16-sdes-v2-3-ticketvalidation.pdfx, SHA256 74d9fd279e13f2661be24319c414ef9128b61c8fc6f30ea62b63f92f94ddbff4,404383 bytes,pin33258484479,22 physical pages,160dpi; exact source identity matched current registered pin and source registry. Actual seven requested PNGs14–20 checked hash/size/1323x1871 dimensions and full PIL decode, all seven actually opened (three two-page images and p20 individually). No OCR. Pinned renderer verified source PDF bytes, no separate local raw PDF download. Printed page numbers equal physical; footers02/2021.

PNG SHA256:
14 1158d69c5e0d8b272ecbaab9a90bdea5cde2d5a8c14cc505bb492fc04879cfb1
15 4b13b26372ad63e9f5387e7d26e43236c4627aac467688d08dbfb0a1649bfb20
16 07b6308a0e69b22737155bbfc7fa32c18cfa4c5f8b0174779d35bb09026044e3
17 6142ba95c7b240e6989a737d777dfa65d79e0ca09bfc3b701a8174567a6b943d
18 3d3a619ff2fb71e846d08075af7feee85504a50186565f837904682ea320040f
19 2c44bbe42a91add16962477e5046518a1bd40d05d409e0014e906f3701b7276e
20 18000322102797cbd6d81a2af46578036e9bbe3583f12013c3cb6b20313b82a5

## Actual body reference comparison

p20 reference(2) explicitly names VDV301-2-1 Common data structures and enumerations,05/2017. Ref(1) Base Services V2.0,02/2018, ref(3) system architecture V1.0,01/2014; no update to Common citation. p14–17 all 15 chapter-reference occurrences are present, unchanged from V2.1 and V2.2:

| Actual V2.3 body locus | Literal (2) chapter | Actual cited 05/2017 chapter | Exact selected dependency document comparison Common V2.2 |
|---|---|---|---|
| p14 T2 StopInformation |2.50|1.48|2.50 SpecificPoint; correct StopInformation2.51|
| p14 §3.2, p15 §3.5, p16 §§3.8,3.11 Subscribe |2.54|1.51|2.54 StopSequence; correct SubscribeRequest2.55|
| p14 §3.3, p15 §3.6, p16 §3.9, p17 §3.12 Unsubscribe |2.60|1.57|2.60 TSPPoint; correct UnsubscribeRequest2.61|
| p15 T4 TicketRazziaInformationEnumeration |3.24|2.23|3.24 literal correct|
| p15 T6 LineInformation |2.31|1.31|2.31 correct|
| p16 T8 RouteDeviation, literal wrong type RouteDirectionEnumeration |3.20|2.19 for literal direction|3.20 direction; correct deviation3.19, distinct TVS-002|
| p16 T8 DoorOpenStateEnumeration |3.9|2.7|3.9 correct|
| p16 T8 VehicleModeEnumeration |3.26|2.25|3.26 correct|
| p17 T11 TripInformation |2.57|1.54|2.57 TimingPoint; correct TripInformation2.58|

All 15 citations inconsistent with explicitly dated05/2017 target, and ten occurrences/four structure targets inconsistent even with the Common V2.2 document corresponding to the official V2.3 service route. Common target body evidence reused from preceding exact pinned reviews, not newly visually reopened in this cycle. No claim about contemporaneous Common V2.3 body from these older references; that source is independently registered/pinned and not yet compared here. Prior confirmed Common V2.0/V2.1 numbering matches printed chapters but cannot override literal citation date or establish author's intended edition. Active disproof of alternative hypothesis: V2.3 correction entry does not change this, actual p18 §4.2.1 limits claimed correction to §3.1.2 in alignment with XSD, and actual p14 still references2.50. p19 table directory is navigation only. No new material revision marks seen on these reviewed rows. This is a separate document-navigation/provenance candidate, not an XSD validator defect. Preserve TVS-002 independently, because correcting a chapter reference does not correct its wrong enumeration type. Do not assign new identity before V2.4 boundary review.

## Authority and existing findings

Exact current root authority manifest re-read: official V2.2-named TVS file remains authoritative; V2.3-named XSD is separately classified integration. Reused already verified official release-tag provenance from SOURCE_LOCATOR_REVIEW_TVS_003_2026-11-28.md: V2.3 uses the same service blob5a4be2b2ba66860f035777ec0458dba0790880e1, Common V2.2 blob468fee6d177e7185dbcd5d3f90cfb114e29e01ae, Enum V2.2 blob2a23b512379b18e8f122ac1272cef8229fb86283; separate named V2.3 integration blob b17591c5b067254dd3e2260f3ef2acd2e18394a9 excluded from official route. Not a fresh upstream-tag retrieval or new XML test. p14 confirms TVS-003 partial correction of Table2 heading only, stale Table1 heading/caption, Table2 caption, and DRTVS21-001 NMToken retained. p15 DRTVS21-002 missing-dot display form and editorial residues retained; p16 TVS-002 wrong direction type persists. Existing semantic findings unchanged; no new count/alias/runtime trigger. No automatic probe or live action.

## Next bounded step

Request TVS_V2.4 physical14–20, exact pin e7caca3de444b3eca15d539572cd4b896e56e5bb608b4827211b51be0ad56c51 /864860 bytes/pin33264912909, 22 physical pages from earlier manifest. Review all original chapter references including new ShortHaul, history §4.3.2 and actual bibliography. Compare actual Common target edition including COMMON_V2.4 pin01c233239d6d488dd814e3c9fc2a21841913298ef25442a21ab9208c4120452a/1689647 bytes/pin33658306978 and COMMON_V2.3 if relevant. Verify actual page content and source identity, not merely history claim. V2.4 official PDF does not imply official executable XSD release. After final bounded reference review and semantic dedup against192/12, decide documentation-only disposition; no registry mutation in this cycle. Continue original Base V2.0/V2.1 convention and wrapper review before V2.1 independent operation duty classification/staging. Accepted24/39,389 recorded/346 reviewed/163 terminal/226 unresolved,88 groups,17 exclusions,5+2 unpaired Gets,3 UDP N/A,0 probes; historical192, supplemental12,77/115/0 runtime unchanged. No XSD, SDK/runtime, device, registry, manufacturer verdict or ai-mem mutation.
