# VRS-006 source-locator and version-boundary review

Status: **gate_pending — original body and scope verified; full gate pending** (2026-11-29).

Starting terminal HEAD 276b12640d6fc8e73c081c569445f4d84260cb10, 186/192. Four VRS-005 closing gates SUCCESS and ai-mem PR #509 merged. New render checkpoint 6166a3e8d6b81c99f2e888b60c8aaae33f67bcf3; handoff 46313689614 SUCCESS.

## Exact pinned evidence

Live screenshots cache miss; reused six exact pinned render archives and generated one new page 107 fallback. Seven material ZIP SHA256 digests match artifact records and CRC checks. All 19 PNG hashes, byte sizes and dimensions independently checked against manifests and exact source pins; ten material pages visually inspected. Ancillary standalone Common archive 15259911773 additionally integrity-checked, not used as new visible evidence.

| Source | Run / artifact | ZIP SHA256 |
|---|---|---|
| VRS V1.0 | 46309135366 / 15329281388 | dd12f95fea9a7cf1d8e2519657f0071b0c27a75c97abbe018c3f4926f5886c11 |
| VRS V2.0 | 46292338388 / 15321988080 | 52da4e99f48f6b6f3fa1250d7223868f2d57528edab1ea9241b34a615bf28b8b |
| VRS V2.0 | 46306080777 / 15328580056 | 40a3b1a9ca33f60f8bbb65571351eca1841f5782c5d2faef1378005db1674bcd |
| VRS V2.4 | 46292351244 / 15322508013 | 04c6bcc992886ee0ad666948f6b2993ad0b516a6c449c4b5215c98ead3bb2960 |
| VRS V2.4 | 46306096789 / 15328290662 | 1d0f9af49d80c4a36ae1f285e44cf9178e8f55431ea52f48e811a2f748ff9242 |
| EN base V1.0 | 46135658545 / 15259631732 | 321229d5afa5519f3049d8622d732d759e656b8c9987a9514b02229bc16eb696 |
| EN base V1.0 | 46313689701 / 15331280230 | 6450defad647a31b62542d3d6edbd91e6c2e45b5db383444bbc9d88cd2970a1c |

| Source | Printed page | PNG SHA256 |
|---|---:|---|
| VRS V1.0 | 42 | e9530d5ee521afe067a38732119894003d264fa905742f5dfa0f07c958bc2ce7 |
| VRS V1.0 | 46 | f88f66d54de99f8dabbb93774db9395582aa7439e229f326dde093358c47f26d |
| VRS V2.0 | 17 | 94250748e1f854f072ed147cfd9efe47792ef724d44b00324dfc801d6693c1c2 |
| VRS V2.0 | 21 | 2c627169be99eeb945c2735c6c4ec17be4cf1d0441a211fe8218ec022a695187 |
| VRS V2.4 | 19 | 323faefbb7c2da312c7da198ab2abadebd747bc301752a8229a7a4b197fed077 |
| VRS V2.4 | 23 | 12708f83ff5aa196b9386ef3c10ad8032ff83cea0319be722a98e26131c68050 |
| VRS V2.4 | 27 | 1d4ceb1bc6753bf86463e2e674caec88972e33be84f709549cb1e02c9ef7d098 |
| EN base V1.0 | 107 | a123f98004adf1e0b76edc08d3e7135910663da7dd55f879d0cb431501cf2a9e |
| EN base V1.0 | 108 | b8f346681c2bdd6e473e3c6f6454308c20b0ce926cd9e5015f9f0027db66a62f |
| EN base V1.0 | 109 | 576d76bf65412c7b170fb76afb92d7fea1e3129f40a50e087e8fd7c63547dd93 |

## Body, actual targets and disproof

VRS-006 confirmed_pdf_defect, documentation_only, info, runtime_match not_applicable. V1.0 p46 §§3.5.7/8 contain two broken generated document references; chapter numbers 10.51/10.52 and 10.57/10.58 match visible EN VDV 301-2 V1.0 pp107–109 Tables 175/176/181/182, but original lost Word target cannot be independently recovered. V2.0 p21 §§2.5.7/8 removes both reference sentences, not a replacement link; V2.4 p23 retains removal. Wrong headings remain in V2.0, corrected separately VRS-004 in V2.4. Three operation tables retain same generic structure names. Shared English technical body, bilingual history. Exact Common V1.0/V2.0 four type declarations identical; V1.0 VRS executable authority unresolved, V2.0 official and V2.4 PR #27 candidate distinct. No XSD mutation, runtime mapping change or executable acceptance claim.

V1.0 p46 visibly ends both references with bold literal "Fehler! Verweisquelle konnte nicht gefunden werden.." (including double full stop). The English technical body names SubscribeRequest & SubscribeResponse and UnsubscribeRequest & UnsubscribeResponse. The surviving chapter numbers are independently verified in the official EN base 01/2014, p107 §10.51 Table 175, p108 §10.52 Table 176, p109 §10.57 Table 181 and §10.58 Table 182. Chapter and structure identity match all four; the exact missing generated Word document field is not recoverable from the published PDF. The base PDF uses Reply-Path while selected XSD declarations use ReplyPath; this is not a new spelling/validation finding in VRS-006 (generic subscription knowledge kept separate). Strongest counter-explanation: intentional placeholder or extracted-text artifact, or VRS-004 duplicate. Rejected by visible bold literal in both paragraphs, matching chapter targets, removal of whole reference sentences already V2.0 while wrong headings persist, and V2.4 heading correction. No corrected hyperlinks asserted. No first earlier publication/intermediate dedicated release established in prior VRS-001/002 catalog; reused without new catalog retrieval. Shared English technical body; bilingual history. EN historical base used for chapter-number reconstruction, not claim of independent DE chapter-number identity.

## Authority and SDK impact

Official VDV-301-1.0 Common 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c (lines 856–881) and VDV-301-2.0 Common 8608e3dcd665c197c34da7f6ec6af5a3758da164 (lines 867–892) re-fetched: four named type declarations identical. Required Client-IP-Address and optional ReplyPort, ReplyPath; response choice Active or OperationErrorMessage. VRS V1.0 service XSD authority unresolved. VRS V2.0 exact official release blob 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7 and V2.4 candidate 07ff2c41731e63fd85b203e4b8e0186136caaaaf at open unmerged PR #27 head 0aa728aab47a7f13b6f36da415581d51592c4ca7 re-fetched: includes Common/Enums V2.0, no service-specific subscription roots or DisplayState aliases. Exact dependency evidence from VRS-004/005 retained. No actual endpoint/callback obligation inferred. Existing semantic classification confirmed_pdf_defect, documentation_only, info, runtime_match not_applicable; no runtime mapping entry. No new instance test because no change in executable acceptance is asserted. No XSD, mapping, semantic or routing modifications. 187/192 recorded, gate pending.
