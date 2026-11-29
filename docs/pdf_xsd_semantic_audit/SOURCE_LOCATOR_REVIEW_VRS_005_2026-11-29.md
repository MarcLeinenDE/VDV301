# VRS-005 source-locator and version-boundary review

Status: **gate_pending — original body and scope verified; executable control gate pending** (2026-11-29).

Starting terminal HEAD 98731f79fee0de1917a9c1b26029558c94345e52, 185/192. Four VRS-004 closing gates verified and ai-mem PR #507 merged. Intermediate render handoffs 46311296605, 46311308239, 46311319988 SUCCESS.

## Exact pinned original evidence

Live screenshots cache miss, direct local download DNS failure; three new deterministic fallback renders and three reused archives. Six ZIP SHA256 digests and ZIP CRC integrity independently verified; all 13 PNG hashes/sizes/dimensions and manifest source SHA256/size matched canonical pins. Seven pages visibly read.

| Source | Run / artifact | ZIP SHA256 |
|---|---|---|
| V1.0 | 46309135366 / 15329281388 | dd12f95fea9a7cf1d8e2519657f0071b0c27a75c97abbe018c3f4926f5886c11 |
| V1.0 | 46311296601 / 15329928152 | 7b349618c0e32e0fe096c4730a4581f84ea2f6149249485c0f65fb6ca408e640 |
| V2.0 | 46292338388 / 15321988080 | 52da4e99f48f6b6f3fa1250d7223868f2d57528edab1ea9241b34a615bf28b8b |
| V2.0 | 46311308204 / 15330336257 | 99eb0650483bb35e6307b626ab4a10aac79105efc2eddd3ebc82d63aaf8a065a |
| V2.4 | 46292351244 / 15322508013 | 04c6bcc992886ee0ad666948f6b2993ad0b516a6c449c4b5215c98ead3bb2960 |
| V2.4 | 46311319976 / 15330206980 | d862625c41e45acfe389adffab758f240a3f281eb45f60a6d9dd4ff9af510df6 |

| Source | Printed page | PNG SHA256 |
|---|---:|---|
| V1.0 | 42 | e9530d5ee521afe067a38732119894003d264fa905742f5dfa0f07c958bc2ce7 |
| V1.0 | 45 | 943c694c2f79e7a2a505d9a076516c86def1c867492d58a1465c6a2fe1a6c333 |
| V2.0 | 17 | 94250748e1f854f072ed147cfd9efe47792ef724d44b00324dfc801d6693c1c2 |
| V2.0 | 20 | 114be7c623c77b321ed7b0dbea6d9c3499b8f96d33aa6579273794d3bafbe144 |
| V2.4 | 19 | 323faefbb7c2da312c7da198ab2abadebd747bc301752a8229a7a4b197fed077 |
| V2.4 | 22 | 7dfd365a124bff60cdaaa3bf3fcfbfc33ee1aabf7206d8129264a8242b106c93 |
| V2.4 | 27 | 1d4ceb1bc6753bf86463e2e674caec88972e33be84f709549cb1e02c9ef7d098 |

## Body, scope, disproof and authority

VRS-005 likely_xsd_defect/high; shared exact typo-like type identifier, not inventory PDF/XSD mismatch. V1.0 p42 Table 5, V2.0 p17 Table 1, V2.4 p19 Table 1 all print Struture. Request detail p45 Table 9, p20 Table 5, p22 Table 6 uses correctly named root and separate +Structure marker, mandatory PauseInterval IBIS-IP.int; caption defect separately VRS-010. V2.4 p27 history does not correct spelling. Exact official V2.0 and PR #27 candidate V2.4 both reference and declare Struture with no corrected type alias; root is correctly PauseRecordingRRMRequest, not type identifier. V1.0 executable authority unresolved. No normalization, new root, runtime trigger or state-machine claim; selected XSD normative. V1.0/V2.0/V2.4 inventory spelling has no missing-glyph/line-break explanation (visibly contiguous and same adjacent ResponseStructure spelling). Detail table's separate +Structure notation describes a correctly named root/structure; not an alternative executable QName. Wrong caption role/name separate VRS-010. Shared English technical body, bilingual V2.4 history. Existing publication catalog and prior exact release trees from VRS-001/002 reused; no earlier/intermediate/later dedicated service publication established. V1.0 historical PDF only, V2.0 first and last available affected official executable service version, V2.4 official PDF plus explicit candidate persistence. Exact upstream VDV-301-2.0 service blob 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7; PR #27 remains open/unmerged at 0aa728aab47a7f13b6f36da415581d51592c4ca7, service blob 07ff2c41731e63fd85b203e4b8e0186136caaaaf. Both match work branch and exact Common/Enums V2.0 8608e3dcd665c197c34da7f6ec6af5a3758da164 / 27e3c183b00381d959622d13c10543123af8eef6. All three identifier occurrences per service schema: operation group reference, global element reference, complexType declaration (V2.0 lines 30/51/52, candidate 29/48/49). No corrected type declaration in either exact closure. Common V2.0 lines 812–817 define mandatory Value xs:int and optional ErrorCode. Single choice alternative PauseInterval has default 1:1. Orthographic inference does not elevate likely_xsd_defect/high to confirmed upstream defect or promote candidate authority.

## Executable controls

Added 16 EV-103 instance controls, eight per exact profile: ordinary correctly named root, explicit historical xsi:type, explicit corrected nonexistent xsi:type, both type names misused as global element names, missing interval, bare scalar, duplicated interval. Expected two valid/six invalid per profile. No requirement to use xsi:type, no claim of operational interval limits, live CVCU behavior, or changed schema acceptance. No XSD mutation, semantic scope/classification change, runtime mapping change or production matcher. 186/192 recorded, gate pending.
