# VRS-008 source-locator and version-boundary review

Status: **gate_pending — original body and version boundary verified; full gate pending** (2026-11-29).

Starting terminal HEAD a7678fb75beca36e3f395bb30e5fb06b9f4efd8a, 188/192. VRS-007 final schema 46316880865 and handoff 46316880848 SUCCESS at exact HEAD; ai-mem PR #516 merged. Canonical semantic entry confirmed_pdf_defect/confirmed, documentation_only, no_runtime_diagnostic, runtime_match not_applicable. No runtime mapping entry.

## Exact original visual evidence

Seven existing pinned-source render ZIPs downloaded again; ZIP integrity clean, archive SHA256 matches earlier reports, source pin hashes/byte sizes and all 16 PNG hashes/sizes/dimensions verified against manifests. Eight material pages visibly reread. No new render request needed.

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
| V2.4 | 23 | 12708f83ff5aa196b9386ef3c10ad8032ff83cea0319be722a98e26131c68050 |
| V2.4 | 27 | 1d4ceb1bc6753bf86463e2e674caec88972e33be84f709549cb1e02c9ef7d098 |

## Body, disproof and authority

V1.0 p42 actual Table 5, p45 §§3.5.4/3.5.4.1/3.5.4.2; V2.0 p17 actual Table 1, p20 §§2.5.4/2.5.4.1/2.5.4.2; V2.4 p19 actual Table 1, p22 §2.5.4 and p23 §§2.5.4.1/2.5.4.2. Eight-entry inventories identify StopRecording (request dash, shared VideoRecordingStateResponseStructure response), not StopRecordingERM. The same correct body headings and prose concerning ERM and RRM under the configured start/stop mode contradict the erroneous name in each request paragraph. StartRecordingERM is a separate operation; ForceStopRecording is another distinct stop operation. Strongest counterhypothesis: StopRecordingERM might denote a separate ERM-only operation or an accepted alias. Complete inventory, actual headings and dual-mode description do not support either reading. V2.4 p27 §§4.1.1/4.1.2 explicitly lists no functional upgrade, subscription-copy/paste corrections and GetVideoRecordingState clarification. The actual p23 request proves the typo remains, irrespective of history wording.

Exact service and dependency files reread at working HEAD, official VDV-301-2.0 tag and exact PR #27 candidate head 0aa728aab47a7f13b6f36da415581d51592c4ca7; matching Git blob identities. Official V2.0 service 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7 group L32/global root L59; candidate V2.4 07ff2c41731e63fd85b203e4b8e0186136caaaaf group L31/global root L56. Both declare VideoRecordingService.StopRecordingResponse using shared response type and distinct ForceStopRecordingResponse; no StopRecordingERM string/declaration in service files, exact Common V2.0 8608e3dcd665c197c34da7f6ec6af5a3758da164 or Enumerations V2.0 27e3c183b00381d959622d13c10543123af8eef6. Both include those exact dependencies; Common includes Enums, Enums none. V1.0 strict service XSD unresolved, V2.4 candidate not official. The document's no-additional-data statement does not authorize creation of a request root, concrete HTTP method/path or device-state test. No new instance acceptance claim, no new XML tests, no XSD change, no semantic or runtime mapping change. Existing VRS-003 compositor conflict independent.

## Version boundary

V1.0 first, V2.0 intermediate and V2.4 last available affected official service PDF; no other dedicated edition or corrected successor in the previously checked VRS-001/002 catalog. No new catalog retrieval; shared English technical body and bilingual V2.4 history. Retain historical classification and evidence, no executable affected profile. 189/192 recorded, full gate pending.
