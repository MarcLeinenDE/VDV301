# VRS-004 source-locator and version-boundary review

Status: **gate_pending — original body and scope verified; full gate pending** (2026-11-29).

Starting terminal HEAD 8fe66731bd85b85ef551c2f57de36bb0e90c2348, 184/192. Four preceding VRS-003 schema/handoff gates verified at exact heads, ai-mem PR #504 merged and facts F-20261129-031/032 reread. Intermediate render handoff 46309135367 SUCCESS.

## Exact pinned original evidence

Live screenshots cache miss, direct local download failed DNS resolution; existing deterministic CI fallback VRS V1.0 pp42,46 SUCCESS. Other exact pinned originals reused. All five ZIP SHA256 match GitHub artifact digests and ZIP CRC checks, all 16 PNG hashes, sizes, dimensions match manifests; source pins and sizes match canonical registry. Seven material pages visibly read.

| Source | Run / artifact | ZIP SHA256 |
|---|---|---|
| V1.0 | 46309135366 / 15329281388 | dd12f95fea9a7cf1d8e2519657f0071b0c27a75c97abbe018c3f4926f5886c11 |
| V2.0 | 46292338388 / 15321988080 | 52da4e99f48f6b6f3fa1250d7223868f2d57528edab1ea9241b34a615bf28b8b |
| V2.0 | 46306080777 / 15328580056 | 40a3b1a9ca33f60f8bbb65571351eca1841f5782c5d2faef1378005db1674bcd |
| V2.4 | 46292351244 / 15322508013 | 04c6bcc992886ee0ad666948f6b2993ad0b516a6c449c4b5215c98ead3bb2960 |
| V2.4 | 46306096789 / 15328290662 | 1d0f9af49d80c4a36ae1f285e44cf9178e8f55431ea52f48e811a2f748ff9242 |

| Source | Printed page | PNG SHA256 |
|---|---:|---|
| V1.0 | 42 | e9530d5ee521afe067a38732119894003d264fa905742f5dfa0f07c958bc2ce7 |
| V1.0 | 46 | f88f66d54de99f8dabbb93774db9395582aa7439e229f326dde093358c47f26d |
| V2.0 | 17 | 94250748e1f854f072ed147cfd9efe47792ef724d44b00324dfc801d6693c1c2 |
| V2.0 | 21 | 2c627169be99eeb945c2735c6c4ec17be4cf1d0441a211fe8218ec022a695187 |
| V2.4 | 19 | 323faefbb7c2da312c7da198ab2abadebd747bc301752a8229a7a4b197fed077 |
| V2.4 | 23 | 12708f83ff5aa196b9386ef3c10ad8032ff83cea0319be722a98e26131c68050 |
| V2.4 | 27 | 1d4ceb1bc6753bf86463e2e674caec88972e33be84f709549cb1e02c9ef7d098 |

## Body, scope and disproof

V1.0 p42 actual Table 5 and p46 §§3.5.7/3.5.8; V2.0 p17 actual Table 1 and p21 §§2.5.7/2.5.8. Both tables correctly list SubscribeVideoRecordingState and UnsubscribeVideoRecordingState, paired with generic SubscribeRequestStructure/SubscribeResponseStructure and UnsubscribeRequestStructure/UnsubscribeResponseStructure. Both detailed headings instead use SubscribeDisplayState and UnsubscribeDisplayState. Adjacent GetVideoRecordingState sections establish recording context. V1.0 prose includes broken generated reference placeholders; VRS-006 remains distinct. V2.4 p19 Table 1 retains correct operation names and p23 §§2.5.7/2.5.8 corrects both detail headings; p27 §4.1.1 no functional upgrade and §4.1.2 bilingual explicit copy/paste correction. Shared English technical body, not independent translations. No new catalog retrieval; VRS-001/002 catalog and historical absence proof reused. V1.0 first affected, V2.0 last affected, V2.4 first corrected official publication. Disproof: potential intentional alternative operation name or service-specific XML root rejected by consistent inventory, generic prose, exact schema declarations and explicit later correction. No extrapolation to a live HTTP endpoint or callback response obligation.

## Authority and SDK impact

Official V2.0 service blob 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7 matches work branch, includes Common and Enums V2.0 (8608e3dcd665c197c34da7f6ec6af5a3758da164 / 27e3c183b00381d959622d13c10543123af8eef6). Exact PR #27 head 0aa728aab47a7f13b6f36da415581d51592c4ca7 still open/unmerged; candidate 07ff2c41731e63fd85b203e4b8e0186136caaaaf matches branch, same dependency bytes checked at exact upstream tag and candidate head. V1.0 historical Common blob 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c verified against VDV-301-1.0; four types at lines 856–881, Common V2.0 lines 867–892. Request required Client-IP-Address plus optional ReplyPort and ReplyPath; response choice Active or OperationErrorMessage. No service-specific subscription roots or DisplayState alias declared in either VRS service schema. Generic types do not prove an executable VRS V1.0 profile. Candidate is not official V2.4 release authority. No claim about actual HTTP endpoint behavior, event payload or DataAcceptedResponse. No new XML instance test required because heading-only defect, no changed validation behavior. Existing bilingual diagnostics, semantic scope and no_runtime_diagnostic / not_applicable unchanged; runtime mapping does not contain VRS-004. No XSD, routing or implementation changes. 185/192 recorded, full gate pending.

## Gate correction

Initial substantive schema gate 46309521587 failed only source_locator_status: twelve Common type locators had shifted arguments (missing authority_detail and wrong component/line hint). Result archive 15329366728 SHA256 ecbd1cd163afec2d6c23cbc0119b2d2dd0d9df6ad1ed001c077431c98dcfd6b9 independently verified, ZIP intact. Handoff 46309521621 SUCCESS. Fixed the twelve metadata objects; no validator, XSD, scope, classification or runtime mapping change. Full rerun pending.
