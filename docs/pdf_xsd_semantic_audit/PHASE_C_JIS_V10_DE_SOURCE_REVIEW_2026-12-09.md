# Phase C — JIS V1.0 German standalone original review

2026-12-09. PHASE-C-JIS-V10-TRANSFER-28. Parent d175bf7340a926102dc49dcc09fec501081be20c. Pinned renderer48341520982 job148436971573 and depth-2 handoff48341520884 job148436971017 SUCCESS. Actual archive16304086981 downloaded and independently verified: 4301416 bytes SHA256 21cf6a35f031c5fa54928ef94f6cd5bc1b41ce0810b56589b471179d2ab01e77 matches GitHub, CRC clean32 entries (30 PNGs+2 JSON). Manifest JIS_V1.0 official_url https://www.vdv.de/301-2-6sds-v1-0.pdfx, SHA256 424181b4932e18b6ac059843fa3978fdcc07a9c6acb553f9fbe8b71ef583da73,772125 bytes,pin34103529949,30 physical pages,160dpi. Exact consecutive1–30; all PNG byte length/hash/dimensions/PIL verify and full pixel decode passed. Actually opened all30 in15 paired images, additional full page20/21 individually. Navigation JSON orientation only. Raw original PDF verified by runner not independently downloaded locally; displayed-scale visual review not exhaustive character audit.

## Visible body inventory

p1–4 cover/title/foreword 301-2-6 July2016; p4 explicitly separated from 301-2 January2014 for independent future updates. p5–7 contents navigation; p8 history11.03.16 spelling corrected, not proof all corrections completed. p9 §1.1 positive JIS role providing timetable-derived journey/route information to querying services, reliable HTTP service, block/trip number example via generic SetData wording; not an extra named SetData endpoint or universal operation floor. §1.2 actual table spans p9–11, visible Table1 caption p11. All27 active operation rows, no visible strike-out at displayed scale, no mandatory/optional operation column. Transcription below: abbreviate JIS prefix JourneyInformationService. and Structure suffix for local types only; '-' means explicit no request structure. Generic S/U and Set responses are unqualified Common types.

| Operation | Inventory page(s) | Request type | Response type | Detail section/page |
|---|---|---|---|---|
| GetAllData |9|-|GetAllDataResponse|1.3 p11–12 T2–3|
| SubscribeAllData |9|SubscribeRequestStructure|SubscribeResponseStructure|1.4 p12|
| UnsubscribeAllData |9|UnsubscribeRequestStructure|UnsubscribeResponseStructure|1.5 p12|
| GetCurrentBlockRef |9|-|GetCurrentBlockRefResponse|1.6 p12–13 T4–5|
| SubscribeCurrentBlockRef |9|SubscribeRequestStructure|SubscribeResponseStructure|1.7 p13|
| UnsubscribeCurrentBlockRef |9|UnsubscribeRequestStructure|UnsubscribeResponseStructure|1.8 p13|
| RetrievePartialTripSequence |9|RetrievePartialTripSequenceRequest|RetrievePartialTripSequenceResponse|1.9 p13–14 T6–8|
| RetrieveSpecificBlockInformation |9–10|RetrieveSpecificBlockInformationRequest|RetrieveSpecificBlockInformationResponse|1.10 p14 T9–10|
| RetrieveSpecificStopInformation |10|RetrieveSpecificStopInformationRequest|RetrieveSpecificStopInformationResponse|1.11 p15 T11–13|
| RetrieveSpecificTSPPointInformation |10|RetrieveSpecificTSPPointInformationRequest|RetrieveSpecificTSPPointInformationResponse|1.12 p15–16 T14–16|
| RetrieveSpecificTimingPointInformation |10|RetrieveSpecificTimingPointInformationRequest|RetrieveSpecificTimingPointInformationResponse|1.13 p16–17 T17–19|
| RetrieveSpecificGNSSPointInformation |10|RetrieveSpecificGNSSPointInformationRequest|RetrieveSpecificGNSSPointInformationResponse|1.14 p17 T20–22|
| RetrieveSpecificBeaconPointInformation |10|RetrieveSpecificBeaconPointInformationRequest|RetrieveSpecificBeaconPointInformationResponse|1.15 p17–18 T23–25|
| ListAllDisplayContents |10|-|ListAllDisplayContentsResponse|1.16 p18 T26–27|
| ListAllLineInformation |10|-|ListAllLineInformationResponse|1.17 p19 T28–29|
| ListAllDestinationInformation |10|-|ListAllDestinationInformationResponse|1.18 p19–20 T30–31|
| ListAllViaPoint |10|-|ListAllViaPointResponse|1.19 p20 T32–33|
| ListAllAdditionalDisplayInformation |10|-|ListAllAdditionalDisplayInformationResponse|1.20 p20–21 T34–35|
| ListAllRoutes |10|-|ListAllRoutesResponse|1.21 p21 T36–37|
| RetrieveAllRoutesPerLine |11|RetrieveAllRoutesPerLineRequest|ListAllRoutesResponse|1.22 p22 T38|
| SetBlockNumber |11|SetBlockNumberRequest|DataAcceptedResponseStructure|1.23 p22 T39|
| SetTripRef |11|SetTripRefRequest|DataAcceptedResponseStructure|1.24 p22 T40|
| SetDisplayContent |11|SetDisplayContentRequest|DataAcceptedResponseStructure|1.25 p23 T41|
| SetCurrentTripIndex |11|SetCurrentTripIndexRequest|DataAcceptedResponseStructure|1.26 p23 T42|
| SetCurrentStopIndex |11|SetCurrentStopIndexRequest|DataAcceptedResponseStructure|1.27 p23 T43|
| SetAdditionalAnnouncement |11|SetAdditionalAnnouncementRequest|DataAcceptedResponseStructure|1.28 p24 T44|
| SetAdditionalTextMessage |11|SetAdditionalTextMessageRequest|DataAcceptedResponseStructure|1.29 p24 T45|

2 Get,2 Subscribe,2 Unsubscribe,8 Retrieve,6 List,7 Set; total27. Two documented triplets AllData/CurrentBlockRef, no final applicability or standalone duty yet. 31 actual service global roots, exact response root RetrieveAllRoutesPerLineResponse points to ListAllRoutesResponseStructure; do not infer root from type. No request structure for Get/List, no invented generic SetData operation. Set operations can change state, no probes.

## Detail observations against exact selected JIS blob8c303db5a9c0548d66b90174d9c329d33092ad24

p12 Table3 TimeStamp1:1, BlockRef/CurrentTripIndex0:1, TripSequence1:*; p13–14 partial request StartingTripIndex/NumberOfTrips1:1 IBIS-IP.int, response TripSequence1:*, no semantic bounds or guaranteed result count derived. SpecificBlockInformation uses DataContent, correct operation distinct from GetAllData. p15–18 specific point requests use required single NMTOKEN (StopRef/TSPPointRef/TimingPointRef/GNSSPointRef/BeaconRef), data TimeStamp and point1:1, choice data/error. p18–21 List data1:* except existing JIS-003 LineInformation XSD1:1. JIS-001 common subscription references p12/13; JIS-002 all7 Set common responses p11,22–24; JIS-004 p22 T38 wrong SetBlockNumberRequest header/caption with LineRef, actual T39 BlockRef; JIS-005 p17 T21 GNSS element vs type preserved. Set request one mandatory field each: BlockRef/TripRef NMTOKEN, DisplayContentStructure, CurrentTripIndex/CurrentStopIndex IBIS-IP.int, AdditionalAnnouncementStructure, AdditionalTextMessage IBIS-IP.string. Common response is immediate typed acknowledgement/error, not successful acceptance always or generic callback mandate. p25 references VDV301-2 and301-2-1; p26–28 table index not locator authority, p29–30 imprint.

## Newly noticed review candidates — not terminal findings

Fresh full-size p20/21 visible body versus exact XSD declarations, no new IDs or registry changes:
- A: p20 §1.19.2 T32 active success element AllViapointInformationData versus actual AllViaPointData. PDF type appears AllViaPoinData (missing t; confirm at native scale if needed), T33 actual heading AllViaPointData. XSD type JourneyInformationService.AllViaPointData. Do not silently normalize case or suffix.
- B: p21 §1.20.2 T34 active success element AllAdditionalDisplayInformationData versus actual AllAdditionalDisplayInformation; matching qualified type JourneyInformationService.AllAdditionalDisplayInformationData. T35 payload matches.
- C: p21 §1.21.2 T36 success element AllRouteData matches XSD, but PDF type JourneyInformationService.AllRouteData versus actual JourneyInformationService.AllRoutesData and T37 heading. Distinguish type-label discrepancy from invalid instance element. RetrieveAllRoutesPerLine uses same response type but distinct root, no automatic new finding.
No matching JIS-specific existing entries identified by initial registry search for AllViaPoint/AllRouteData/AllRoutesData; full deduplication including alternative spelling/semantics and historical reports still required. Independently inspect EN original counterparts, historical XSD declarations, notation and version boundaries; active disproof and executable evidence when appropriate before formal finding decision. Preserve all192 historical IDs/coverage separately from any eventual additional record; do not silently increase frozen baseline or conflate these with JIS-005. Block final JIS transfer until disposition handled per canonical methodology.

Next request EN aggregate physical70–85 (bounded surrounding JIS chapter, confirm actual start/end and expand if needed). Then general rules and Common exact source reviews. No normative row classification or final catalog credit yet. Accepted18/39,350/307/163/187,83 groups,17 exclusions,5 documented+2 integration-only unpaired Gets,192 historical IDs/boundaries,77/115/0 runtime,0 probes unchanged. No XSD, registry, runtime, live operation or ai-mem mutation.

## Explicit correction — candidate E source backcheck 2026-12-10

The earlier description above that the German specific-block response uses DataContent is superseded, not erased: actual DE p14 §1.10.2 Table10 row a names +JourneyInformationService.Data, just as EN p75 §9.6.9.2 T58. DE p12 T2/3 and EN p73 T50/51 correctly identify the shared GetAllData payload DataContent. Both affected publication loci, one independent defect JIS-010. Re-downloaded both exact archives, hashes/CRC and four images verified and actually reopened. See [disposition and original backcheck](PHASE_C_JIS_V10_CANDIDATE_E_DISPOSITION_2026-12-10.md) for precise pins and controls. Prior EN-only/correct-DE attribution is invalid; historical text remains for traceability. No additional whole-document review credit.
