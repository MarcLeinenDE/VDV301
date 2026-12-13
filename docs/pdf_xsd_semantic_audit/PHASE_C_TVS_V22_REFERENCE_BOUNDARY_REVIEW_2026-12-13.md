# Phase C — TVS V2.2 reference boundary and contemporaneous Common comparison

2026-12-13; PHASE-C-TVS-V21-TRANSFER-36; parent 413e070d865b7b105abf917ce3ca7624faec0c3d. Render49127284362 and handoff49127284371 directly checked SUCCESS for exact parent.

## Actual original TVS V2.2 verification

Downloaded archive16680709743,775619 bytes, independently computed SHA256 1436000e7e3823a92211050ae824ad83114bdd30e8e4812e0b8983de9c092fb8 equals GitHub digest;9 entries CRC clean. Manifest TVS_V2.2, official URL https://www.vdv.de/301-2-16-sdes-v2-2-ticketvalidation.pdfx, SHA256 1915a1b12c24386e9a8ab5638fd88af6a442b5e42586b7b2d48f03e9a4205083,785931 bytes,pin33255245725,22 physical pages,160dpi; source pin independently matched current registry. All7 PNGs14–20 checked hash/size/dimensions/full decode and actually visually opened. 1324x1871. Raw PDF not locally rehashed; pinned renderer verifies source bytes. Actual footers 08/2019, printed page equals physical.

PNG SHA256:
14 847b2f3c1f6345741f338b6f5d1695a952adc71c9cc0f8458f9ebe3814288a83
15 cc0f6bd0a332f123c272b1319393bfe1a686774d5d6f3f7b604eb5131ce88f34
16 e8879e9efbf86d2eb5bdf4cd2c4d7c7980eb7bd008c797d0a812367dacc93b10
17 b155ea9efb6e7b078ef896d642b8b7299fc84c48367e4e2b9213af3b73fae2b9
18 861618db1af6d4ea29299e3249eb6bbd47c8a953a1d1808f53c21d6a8e2b07c4
19 d10b091e4e1eec6cc759bf26ed1cb8b3da6087382e04f6ce3efd53ab1206584e
20 405e361261d51f016dc10f9c7ff54d093858d2752ac84d5759304c9b537fee3c

Actual p20 bibliography (2) continues to name VDV301-2-1 Common data structures and enumerations, 05/2017; (1) Base Services V2.0,02/2018; (3) system architecture V1.0,01/2014; (4) EN13149. Exact historical reference date unchanged from V2.1. Actual p14–17 all15 references to nine distinct chapter numbers unchanged, even though formal tariff-stop operation detail names changed. p18 §4.1.2 explicitly documents rename; no Common reference correction in V2.2 history. p19 table directory navigation only. Existing TVS-003 stale captions and TVS-002 wrong enum remain separate; no new finding IDs or scope change to those historical records.

## Actual contemporaneous Common V2.2 comparison

Reused actual archives16105513914 (4783028 bytes, SHA256 004196c7ec100f4c0d50416a27ee9ce2a344d2bed73447d1aa0a7b1a56f1934a) and15459876490 (1046421 bytes, SHA256 a2ec6b33a141cb67edb25789d0e8a86c0e4bb3119ad1ae0cc5c3d4ebd01b136a). Both match previously verified digests, CRC clean. Manifests COMMON_V2.2 SHA256 85168c2012e81a9a2186c98859f04f959d783b5e33b631104a1b90b29fceb203,1411558 bytes,pin33614504943,55 pages. All35 PNGs technical byte/hash/dimensions/full decode passed; ten actual pages25,30–34,36–37,40–41 visibly opened, footers08/2019. Not a new exhaustive audit of the whole Common publication.

| TVS V2.2 locus | Literal (2) chapter | Actual Common V2.2 chapter target | Correct chapter for named structure/type in Common V2.2 |
|---|---|---|---|
| p14 T2 StopInformation |2.50|p30 §2.50 T50 SpecificPoint|p30 §2.51 T51 StopInformation|
| p14 §3.2, p15 §3.5, p16 §§3.8,3.11 Subscribe |2.54|p31 §2.54 T54 StopSequence|p32 §2.55 T55 SubscribeRequest|
| p14 §3.3, p15 §3.6, p16 §3.9, p17 §3.12 Unsubscribe |2.60|p33 §2.60 T60 TSPPoint|p34 §2.61 T61 UnsubscribeRequest|
| p15 T4 TicketRazziaInformationEnumeration |3.24|p41 §3.24 T89 correct|same|
| p15 T6 LineInformation |2.31|p25 §2.31 T31 correct|same|
| p16 T8 RouteDeviation, literal wrong type RouteDirectionEnumeration |3.20|p40 §3.20 T85 RouteDirectionEnumeration|p40 §3.19 T84 RouteDeviationEnumeration (TVS-002 separately)|
| p16 T8 DoorOpenStateEnumeration |3.9|p37 §3.9 T74 correct|same|
| p16 T8 VehicleModeEnumeration |3.26|p41 §3.26 T91 correct|same|
| p17 T11 TripInformation |2.57|p32 §2.57 T57 TimingPoint|p33 §2.58 T58 TripInformation|

All15 printed references still fail the explicit cited May2017 chapter numbering, as in V2.1; even substituting contemporaneous Common V2.2 would leave ten occurrences at four distinct wrong structure targets. Remaining five occurrences point to the literal named types in V2.2, including the separate wrong-type issue TVS-002. Do not count these two manifestations of the same reference issue as independent finding identities. Actual body confirms the later shift by one in the four chapter numbers. Both Common V2.0 and V2.1 were already verified to fit literal old chapter numbers; this does not establish an intended alternative edition. Strong disproof of a mere bibliography-only typo: substituting the same-era Common V2.2 still leads to unrelated structures for ten references. No assumption of exact author intent or correction boundary yet.

## Executable version significance, not new runtime validation

Fresh TVS V2.2 service file blob5a4be2b2ba66860f035777ec0458dba0790880e1 includes Common V2.2 and Enumerations V2.2. Fresh actual dependency blobs468fee6d177e7185dbcd5d3f90cfb114e29e01ae and2a23b512379b18e8f122ac1272cef8229fb86283 match prior official tag review. p32 §2.56 T56 SubscribeResponse V2.2 is sequence Active0:1,Heartbeat0:1,OperationErrorMessage0:1, exact selected structure corroborates. Meaningful-data recommendation not structural minOccurs; no callback ACK inference. p34 §2.62 T62 UnsubscribeResponse PDF Active0:1/error0:1 vs exact selected XSD mandatory Active and optional error, existing CE-024; do not import V1.0 choice or waive Active. Request spelling Reply-Path vs selected ReplyPath remains CE-025. p25 T31 LineCode optional now present, not permission to extend V2.1 selected type. p40 T84/T85 separate direction/deviation enums; p40 T86 visible struck-out SystemDocumentationService/SystemManagementService rows are historical revision marks, not active entries; do not derive new findings from extracted struck-out names. p41 T89 razzia/norazzia; T91 Air vs air is existing CE-007. No fresh compile, instance test, executable adjudication, live subscription or XSD edit. These comparisons are relevant only to future V2.2 profile, not to V2.1 dependency selection.

## Next bounded step

Request TVS_V2.3 physical14–20 based on confirmed adjacent manifest page count22. Verify actual archive and visual body including reference(2), history and technical references. Then equivalent TVS_V2.4 and relevant actual Common target edition(s), check if claimed §4.3.2 correction was complete. Final candidate disposition requires full boundary, semantic dedup against192 historical/12 supplemental, no duplicate TVS-002. Continue Base V2.0/V2.1 and wrapper review before independent operation duty classification and module staging. No new credit. Accepted24/39,389 recorded/346 reviewed/163 terminal/226 unresolved,88 groups,17 exclusions,5+2 unpaired Gets,3 UDP N/A,0 probes; historical192, supplemental12,77/115/0 runtime unchanged. No registry, SDK/runtime, XSD, device, manufacturer verdict or ai-mem mutation.
