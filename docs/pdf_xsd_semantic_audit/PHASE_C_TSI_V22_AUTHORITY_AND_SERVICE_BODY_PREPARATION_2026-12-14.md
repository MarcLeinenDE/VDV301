# Phase C — TSI V2.2 authority and service-body preparation

2026-12-14; PHASE-C-TSI-V22-TRANSFER-41. Exact parent bb2b8ed1c816a41cbc2e2834b5d3f4f2fce2a9dc. Final schema49354613372/job151884951507 and handoff49354613770/job151884951390 SUCCESS directly verified for exact HEAD; final artifact16791733460 metadata 112019 bytes SHA256 32a39d251f5c94a2832f2a78c0eb925844f490a2c46aebb7de7ed31c4bfecd05 (not downloaded). Actual substantive integration ZIP16790483978 independently rehashed 112103 bytes SHA256 438133e751bb7057b2cf41e9c1ee6e3b5b7e56bf2cf56968546942596b8aac12, CRC clean, all27 status files and all27 CSV exit codes zero. Actual final log confirms 29/430/387/163/267,13179 ordinary fixtures,192 locators and76 upstream checks. Reviewed ai-mem PR1168 merged ed0f96f672c8d8e0eeaf41b5b5a0164ed531a971, four changed files read back; F-20261214-004/005; cleanup issue1169 because connector lacks ref deletion. No automatic synchronization.

## Selected exact authority

Nine file/ref combinations re-fetched: each of the following three work files plus official upstream VDV-301-2.2 and VDV-301-2.3. All blobs match. Root-authority list classifies all three official. No independent new exhaustive public catalog search.

| File | Exact Git blob |
|---|---|
| IBIS-IP_TrainSetInformationService_V2.2.xsd | 7ab1f8f892bfcea2a8b8a055f07de92c143356f9 |
| IBIS-IP_common_V2.2.xsd | 468fee6d177e7185dbcd5d3f90cfb114e29e01ae |
| IBIS-IP_Enumerations_V2.2.xsd | 2a23b512379b18e8f122ac1272cef8229fb86283 |

TSI includes Common only (commented include inert), Common includes Enum, Enum no include. One service-global and same-name group-local TrainSetInformationService.GetTrainSetCompositionResponse. No Get request or TSI-specific lifecycle root; Common five actual globals SubscribeRequest/SubscribeResponse/UnsubscribeRequest/UnsubscribeResponse/DataAcceptedResponse. Enum eleven actual NetEx submode globals: Rail, Coach, Metro, Bus, Tram, Water, Air, Telecabin, Funicular, Taxi, SelfDrive (each Submode, type corresponding Enumeration, default unknown). Total 17 globals, not 17 service operations. Re-read exact Common request and response types: Client-IP-Address mandatory, ReplyPort/ReplyPath optional; SubscribeResponse sequence Active, Heartbeat, OperationErrorMessage all optional; UnsubscribeResponse sequence Active mandatory and OperationErrorMessage optional. Heartbeat typed IBIS-IP.duration, optional nonzero offered interval described by annotation. DataAcceptedResponse distinct choice; existence of root not proof of TSI receipt obligation. ErrorCodeEnumeration adds OperationNotSupported in exact Enum V2.2. No universal unsupported encoding or support verdict. Independent documentary binding and general convention review pending.

TSI Get response outer sequence SingleCoach type SingleCoachInATrainSet 1..unbounded; inner seven fields CoachType and CoupledSide 0..1, CoachNumber, FrontCabin, RearCabin, CoachPositionInTrainSet, CoachState 1..1. CoupledSide None/A/B/A+B, CoachState Master/Slave/Neutral/Unknown. Position and cabin annotation not XSD range/enum restrictions. Historical TSI-001 V2.1 only, exact V2.2 correction boundary; DRTRAINSET-002 V2.2 TSI corrected comparison, TSM remains affected. No new ID or runtime scope.

## Pinned original source

TRAINSET_V2.2, bilingual edition 08/2019, registered URL https://www.vdv.de/301-2-14-sdes-v2-2-trainsetservices.pdfx, SHA256 c1946694a1809933a9a4a23adff1c551effdb0a2fbc6a7f7f68faec0b0c7bd6e, 1744296 bytes, pin33239594518, 54 pages. Three actual local ZIPs independently rehashed, CRC clean, manifests checked exact source hash/size/page count, all 54 distinct PNGs checked SHA256/size/dimensions/full decode. Actual artifact listings re-fetched for all three run associations and match SHA/size. Raw PDF not downloaded or independently rehashed. No OCR. Visually reopened exactly 11 pages (19–26,31,51–52); other 43 integrity-only at this checkpoint, prior full publication review retained.

| Artifact / run | PNGs | ZIP SHA256 |
|---|---:|---|
| 16728817462 / 49240253004 | 35 | 7f2c8fd59df284ea8d50a47d849df547ad57e0c44ee42d462cb4671628395860 |
| 14922903550 / 45402521643 | 9 | 6e9fa8bbde483cb23c3548541c1a29ee4c012248980e547204d1610a6a37cf1f |
| 16720778011 / 49222151330 | 10 | da8ba8cbcf1965492a537aca8567aa7ded0bd5c608e55b8d067e0c3725c55852 |

| Visually reopened page | Actual PNG SHA256 |
|---|---|
| 19 | 127dbd9ebb39770945d31c83c63bae104f59f387a1b5f7069b73f035caa1c7a5 |
| 20 | 883de636af13095fce003187b326cc68ba0c8f46eaeaf6940b591d56a168bdfd |
| 21 | c5921cb195cdc94876424bf58ad8a1a17ad6f5bf70579e087e7007b8f251407e |
| 22 | cd28bb6f03da2aafccfef90f1423edd698cd1658d5de2d0da7ac1686928355a0 |
| 23 | 9739e3a27061e7477f009fcee441f5bc0530aa8c3a14e266e40b2504138972e5 |
| 24 | f819a26753e9184af5e3aef00b19eed7fb8f55de8ae4dcb940f8ded4c9c08a18 |
| 25 | 4e4c17bd747d5e490b1e10a7d4bbb6840b3aef3cdf3a70f5139c04dab6b14fe5 |
| 26 | 8290e3247be455c330dfa75d0668cf7b75e8be16ebdfaec64e2f80309cfca14d |
| 31 | f943094a9017c9ff85c96fad24bcd84080c9be52ac4a11e18365037e0a9ebce7 |
| 51 | af8a3b3ea5b655198fa94a39afa423e1cfde38b0424340ce4bd4ebd39125dce2 |
| 52 | e5ddb9cc04d5e45ba29203e9e3c360e4a3318bb8505af1d863b29223b5d3c3c7 |

**Evidence transcription correction (not a finding scope change):** PHASE_C_TRAINSET_COUPLEDSIDE_DISPOSITION_2026-12-14.md printed p31 hash with missing characters `80` after `d840` (62 hex instead of 64). Actual bytes and manifest both yield the 64-hex p31 hash above. Original archive hash and run association match, actual p31 lower diagram remains flat with solid CoupledSide; registry stores correct archive pin, not the mistyped PNG hash. Also rehashed V2.1 p25/p30 from artifact16718622907; those hashes match earlier report. Preserve historical report, correct provenance by this explicit addendum. No changed finding identity, body locator, scope or XSD. No Memory amendment necessary for hash itself (the Memory fact records no PNG hash).

## Actual visible service and scope review

pp19/21 §§3.1–3.2 flexible partial service and partial operation implementation, correct number/order/orientation and reinitialization after composition changes; pp20/22 §3.3 distinguishes coach-local publication from trainset-specific services and project-dependent proxies. p23 §4.1 alternative proprietary/VDV300 solutions and required correct information rather than universal TSI duty; §4.2 provided in each coach IP network if provided, train computer or OBU; §4.3 bare SRV example coach-local (DRTRAINSET-001 negative control). p24 §4.4 HTTP, multicast/sntp-server TXT not required. Unnumbered §4.5 three operation rows; Get request none, literal response root, other type cells empty; no optional markings. §§4.5.1.1–2 pp24–25 exact wrapped response, both four-value enums shown; optional CoachType and CoupledSide explicitly minOccurs=0/dashed, mandatory CoachState solid; 1..unbounded SingleCoach. p26 §§4.5.2/3 references generic SubscribeRequest/Response and UnsubscribeRequest/Response in VDV301-2-1. No visible deletion marks on relevant body claims. p31 TSM distinct service and stale flat/solid CoupledSide illustration; not transfer its all-OBUs trainset-network statement to TSI. p51 §11.1.2 bilingual multi-coach correction, §11.1.3 description correction of CoupledSide enum, no proof all depictions corrected. p52 explicitly cites Base V2.0 02/2018 and Common 05/2017. Selected Common V2.2 versus cited publication must be independently assessed; changed response sequence/Heartbeat and exact generic roots do not by themselves establish intended citation or receipt semantics. No new bibliographic finding without dedup and source comparison.

Next: reopen exact cited Base/Common 05/2017 and selected Common V2.2/GC V2.2 bodies and relevant §§7–10, evaluate three independent duties and ordinary family, exact lifecycle/root/heartbeat/receipt and response convention context; check possible bibliographic mismatch against existing findings before registration. No automatic probe, no module or catalog credit yet, historical192, supplemental17, accepted29/39. No XSD/runtime/dependency changes.
