# VRS-003 source-locator and version-boundary review

Status: **gate_pending — original body and authority boundary verified; full gate pending** (2026-11-29).

Starting terminal HEAD ab7445dae40a45b8d8810a6b43060cd99d44319b, 183/192. VRS-002 final schema 46294236711 and handoff 46294236818 SUCCESS; ai-mem PR #499 merged. Intermediate render handoff gates 46306065349, 46306080806, 46306096784 SUCCESS. Canonical corrected finding and reviewed-not-implemented mapping unchanged.

## Exact original visual evidence

Interactive screenshot requests for V1.0 p43, V2.0 p18, V2.4 pp20–21 returned cache miss; native text alone not credited. Three new pinned-source render runs SUCCESS, ZIP integrity, SHA256, source pin/size and all eight PNG hashes, sizes and dimensions independently verified.

| Source | Run / artifact | ZIP SHA256 |
|---|---|---|
| V1.0 | 46306065345 / 15327658939 | 34952109a025b9d2c882b4f41f553f3ace8dd90bd71d9742107e7c894212a381 |
| V2.0 | 46306080777 / 15328580056 | 40a3b1a9ca33f60f8bbb65571351eca1841f5782c5d2faef1378005db1674bcd |
| V2.4 | 46306096789 / 15328290662 | 1d0f9af49d80c4a36ae1f285e44cf9178e8f55431ea52f48e811a2f748ff9242 |
| V2.4 history reused | 46292351244 / 15322508013 | 04c6bcc992886ee0ad666948f6b2993ad0b516a6c449c4b5215c98ead3bb2960 |

| Source | Page | PNG SHA256 |
|---|---:|---|
| V1.0 | 43 | 7b95e703c90744d6498b560def199aa03fb0c24820db31265a43b183d1a0f0da |
| V1.0 | 44 | edaac178df142d2e7307d4fc1377db468b2c7155126a01b3ee3f6e2343e05a3c |
| V2.0 | 18 | 19b8896b69a28752ad400a4e1c6f75371480da2a7530453599b503ef5f3a5da4 |
| V2.0 | 19 | 9c9a702493c78ee408e03bc07efecd7b86d3b2800d2dc5174e7c820285921da3 |
| V2.0 | 21 | 2c627169be99eeb945c2735c6c4ec17be4cf1d0441a211fe8218ec022a695187 |
| V2.4 | 20 | 46f9e21160233fe3817311622ebd82f825ae0e459ecc5bedd231fd813cbb0c70 |
| V2.4 | 21 | bb4374f2cb7b31e9069c893dc207d8edf1b1bbf14061ae72d87cfe2b5619ab5e |
| V2.4 | 23 | 12708f83ff5aa196b9386ef3c10ad8032ff83cea0319be722a98e26131c68050 |
| V2.4 | 27 | 1d4ceb1bc6753bf86463e2e674caec88972e33be84f709549cb1e02c9ef7d098 |

Base raw archive 9892036202 SHA256 263b468f0d5752fa160e7d03e5097482c49e3e56650c8b33d014cc0cf5297030 matched; ZIP clean. Exact raw V1.0 DE PDF SHA256 2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75 / 1790447 bytes; Base V2.0 fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 / 2374295 bytes match canonical pins. Fresh local 150dpi renders visually read V1.0 DE p52 §6.1.3.1–3, V2.0 pp84–86 Tables 9/10 and bilingual §6.1.3.3. Leading minus valid XML-choice marker; lower-case labels indicate alternatives. Grouping column is documentary. Thirteen pages visually read total (nine service pages, four base). V1.0 EN base not independently read.

## Corrected interpretation and disproof

V1.0 p43 §3.5.1.2 actual Table 6 and V2.0 p18 §2.5.1.2 actual Table 2 identical response layout. State a/-1:1, ordinary AlarmArchiveFillLevel 1:1 and OperationErrorMessage 1:1, StartStopMode b/-1:1. Left blank grouping region spans the first three rows; alternative labels and row-specific multiplicities remain explicit. Retain the authoritative corrected interpretation (ordinary required peers and a/b choice). Even a competing grouped-a reading would require multiple elements together and contradict the XSD four-way choice. No invented full PDF-derived executable grammar or sequence repair. V1.0 p44 Tables 7/8 and V2.0 p19 Tables 3/4 confirm enum value context. V2.0 p21 §2.5.5.2/§2.5.6.2 explicitly reuse shared response. VRS-007 withdrawal remains binding, not resurrected.

V2.4 p20 Table 2 outer a VideoRecordingState / b OperationErrorMessage share -1:1 cell; Table 3 pp20–21 nested State 1:1, AlarmArchiveFillLevel 0:1, StartStopMode 0:1. p23 shared response reuse; p27 §4.1.2 explicitly clarifies GetVideoRecordingState response, no functional upgrade. Separate copy/paste observations remain VRS-004/008/011; no extra progress credit.

Exact official V2.0 service 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7 and candidate V2.4 service 07ff2c41731e63fd85b203e4b8e0186136caaaaf match respective upstream content and blob. Common 8608e3dcd665c197c34da7f6ec6af5a3758da164 and Enums 27e3c183b00381d959622d13c10543123af8eef6 exact in official release, PR head and work branch. V2.0 lines 40–46 four-way xs:choice (default exactly one); V2.4 lines 39–43 outer choice, lines 61–65 nested xs:sequence. All six global response roots share the exact type in both schemas. No claim about live device behavior or operation obligation. V1.0 strict authority unresolved and V2.4 candidate-only remain VRS-001/002. No new catalog retrieval; preceding catalog and release review reused.

## Executable evidence

Prior final result archive 15322399684 independently rehashed 26f1dd40f65f44a4dbc9b2797b992c2612299de4578e436dc65e16d2590e78ae and ZIP clean; EV-103 log shows 361 OK lines and existing three official V2.0 cases / one V2.4 candidate control. State alone valid, State+fill invalid (decisive mismatch, not full PDF shape), State+StartStopMode invalid (both PDF choice and XSD reject, not mismatch evidence), nested candidate group valid. EV-166 archive 10346331279 SHA256 da205bc769db11a5406a11de1c2febeb6c38745924d51835fe7a22b6fd978309 rechecked ZIP. Added 108 structural matrix cases (six global response roots x ten official V2.0 and eight candidate V2.4 shapes) to existing EV-103 harness. Single-field controls, State plus ordinary peers including both required peers, a/b exclusion, empty choice, cross-version shape; candidate nested required/optional, error alternative, both branches, missing State, wrong sequence and flat legacy shape. Expected results pending execution. Test-only controls, not operation-state-machine validation or runtime matcher. Existing strict XSD invalid advisory retained, only after attributable official V2.0 schema rejection. No XSD mutation, no semantic or runtime mapping change. 184/192 recorded, full gate pending.
