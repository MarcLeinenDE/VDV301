# VRS-010 source-locator and version-boundary review

Status: **gate_pending — original body and version boundary verified; full gate pending** (2026-11-29).

Starting terminal HEAD 6991789b84a29f2108a54f91dcfe4459ddf48d93, 190/192. Four VRS-009 gates 46318625365 / 46318625401 / 46318759227 / 46318759277 SUCCESS; ai-mem PR #520 merged. Canonical semantic entry and bilingual diagnostics unchanged.

## Exact pinned original evidence

Live screenshots cache miss; seven reused deterministic fallback ZIP archives matched historical SHA256 digests, ZIP CRC integrity clean, source SHA256/size matched canonical pins, all 16 archived PNG hashes, byte sizes and dimensions matched manifests. Seven material pages visually reread (including operation inventories and V2.4 history). Extra V2.4 archive was downloaded/verified but its three pages not newly visually reviewed.

| Source | Run / artifact | ZIP SHA256 |
| --- | --- | --- |
| V1.0 | 46309135366 / 15329281388 | dd12f95fea9a7cf1d8e2519657f0071b0c27a75c97abbe018c3f4926f5886c11 |
| V1.0 | 46311296601 / 15329928152 | 7b349618c0e32e0fe096c4730a4581f84ea2f6149249485c0f65fb6ca408e640 |
| V2.0 | 46292338388 / 15321988080 | 52da4e99f48f6b6f3fa1250d7223868f2d57528edab1ea9241b34a615bf28b8b |
| V2.0 | 46311308204 / 15330336257 | 99eb0650483bb35e6307b626ab4a10aac79105efc2eddd3ebc82d63aaf8a065a |
| V2.4 | 46292351244 / 15322508013 | 04c6bcc992886ee0ad666948f6b2993ad0b516a6c449c4b5215c98ead3bb2960 |
| V2.4 | 46311319976 / 15330206980 | d862625c41e45acfe389adffab758f240a3f281eb45f60a6d9dd4ff9af510df6 |
| V2.4 | 46306096789 / 15328290662 | 1d0f9af49d80c4a36ae1f285e44cf9178e8f55431ea52f48e811a2f748ff9242 |

| Source | Printed page | PNG SHA256 |
| --- | ---: | --- |
| V1.0 | 42 | e9530d5ee521afe067a38732119894003d264fa905742f5dfa0f07c958bc2ce7 |
| V1.0 | 45 | 943c694c2f79e7a2a505d9a076516c86def1c867492d58a1465c6a2fe1a6c333 |
| V2.0 | 17 | 94250748e1f854f072ed147cfd9efe47792ef724d44b00324dfc801d6693c1c2 |
| V2.0 | 20 | 114be7c623c77b321ed7b0dbea6d9c3499b8f96d33aa6579273794d3bafbe144 |
| V2.4 | 19 | 323faefbb7c2da312c7da198ab2abadebd747bc301752a8229a7a4b197fed077 |
| V2.4 | 22 | 7dfd365a124bff60cdaaa3bf3fcfbfc33ee1aabf7206d8129264a8242b106c93 |
| V2.4 | 27 | 1d4ceb1bc6753bf86463e2e674caec88972e33be84f709549cb1e02c9ef7d098 |

## Actual body, disproof, and exact authority

VRS-010 confirmed_pdf_defect/confirmed, documentation_only, no_runtime_diagnostic, runtime_match not_applicable. Actual V1.0 p45 Table 9, V2.0 p20 Table 5 and V2.4 p22 Table 6 are request tables; caption incorrectly says response and shortens VideoRecordingService.PauseRecordingRRMRequest to VideoRecordingService.PauseRecordingRequest. Actual body heading, correct table header, mandatory PauseInterval 1:1 IBIS-IP.int, operation inventory and following response section disprove a distinct response or alias. Official V2.0 and exact open PR #27 candidate V2.4 use distinct request and response roots and exact historical request type PauseRecordingRRMRequestStruture, separately VRS-005; no shortened alias in either closure. V1.0 executable authority unresolved. No XSD mutation, alias, runtime matcher, routing change or live behavior claim.

All three captions literally read “Description of response structure VideoRecordingService.PauseRecordingRequest”. Actual section headings §§3.5.3.1/2 (V1.0) and §§2.5.3.1/2 (V2.0/V2.4) distinguish request and response. The inventories p42 Table 5, p17 Table 1, p19 Table 1 explicitly list the historical request type and common response type. Strongest counterhypothesis: caption names an alternate request or response structure, or the apparent discrepancy is merely the historical type typo. The header, required interval field, subsequent response text and exact global roots disprove these readings; the type spelling itself is not this finding.

Fresh exact work-branch and official VDV-301-2.0 XSD blob equality: 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7 (group L30–31, global request L51, type L52–56, global response L57). Fresh exact PR #27 head 0aa728aab47a7f13b6f36da415581d51592c4ca7, confirmed open/unmerged: candidate 07ff2c41731e63fd85b203e4b8e0186136caaaaf (group L29–30, request L48, type L49–53, response L54). Both include exact official Common 8608e3dcd665c197c34da7f6ec6af5a3758da164 and Enumerations 27e3c183b00381d959622d13c10543123af8eef6; same bytes at both upstream refs and work HEAD. Common includes Enumerations; no additional includes in Enumerations. No PauseRecordingRequest token anywhere in either exact transitive closure. Existing VRS-005 EV-103 tests cover historical exact request type/root behavior, no new XML acceptance or device-state claim; no additional instance tests needed for the caption alone. No XSD, semantic classification, production resolver or runtime mapping change.

## Scope

V1.0 first, V2.0 intermediate and V2.4 last available affected official PDF in the catalog rechecked during VRS-009; no earlier/intermediate additional or later corrected dedicated edition established. Shared English technical body, bilingual V2.4 history. No affected executable profile: V1.0 unresolved, V2.0 official and V2.4 candidate are contextual comparators only. V2.4 history p27 §§4.1.1/2 names other corrections; caption visibly remains. Reuse catalog evidence from VRS-009, no new catalog retrieval. 191/192 recorded, full gate pending.
