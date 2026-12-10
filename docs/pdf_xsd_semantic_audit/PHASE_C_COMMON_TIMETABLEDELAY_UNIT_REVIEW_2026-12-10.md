# Phase C — Common TripInformation.TimetableDelay unit conflict (intermediate)

2026-12-10. PHASE-C-JIS-V10-TRANSFER-28 / Common unit review. Parent a9ac7c627e3d7c31ab3ae53c558682719e5f4aa9. JIS-010 terminal handoff 48528936053 SUCCESS; ai-mem F-20261210-007 and dated sync entry already present, no duplicate write. No new finding identity or closure claimed.

## Observations

Prior exact-byte EN January 2014 p108 §10.54 T178 minutes: PHASE_C_JIS_V10_EN_COMMON_WRAPPER_REVIEW_96_113_2026-12-10.md (render archive16366821088, prior verification). Not freshly reopened in this session. Prior pinned May2017 p21 §1.54 T54 observation: PHASE_C_JIS_V10_COMMON_SOURCE_REVIEW_21_36_2026-12-10.md. Fresh official web screenshots of these standalone Common pages inspected (not independently byte-hashed in this session):

| Source | Printed page / actual body | TimetableDelay |
| --- | --- | --- |
| [May2017](https://www.vdv.de/301-2-1-sds.pdfx) | 21 §1.54 T54 | 0:1 IBIS-IP.int, minutes |
| [V2.0](https://www.vdv.de/301-2-1-sds-v-2-0.pdfx) | 29 §2.57 T57 | 0:1 IBIS-IP.int, seconds, negative early |
| [V2.1](https://www.vdv.de/301-2-1-sds-v2-1-commonstructure-enums.pdfx) | 31 §2.57 T57 | same seconds |
| [V2.2](https://www.vdv.de/301-2-1-sdes-v2-2-commonstructure-enums.pdfx) | 33 §2.58 T58 | same seconds |
| [V2.3](https://www.vdv.de/301-2-1-sdes-v2-3-commonstructure-enums.pdfx) | direct open failed | unverified, request pinned fallback |
| [V2.4](https://www.vdv.de/301-2-1-sde-v2-4-commonstructure-enums.pdfx) | 36 §2.57 (caption on continuation not reopened) | same seconds |

No visible deletion mark on the material row in the five opened pages. V2.0 history p38–39 extracted text has no explicit unit change in the listed items; visual access failed, no conclusion from history alone. DE July2016 aggregate literal web text search TimetableDelay no match; absence not proven. EN direct opening failed. Local direct download failed DNS. Fallback required; V2.3 first, pages30–38 a bounded navigation/render window, not asserted locator. Exact source pin d59620b22e7f6d3e47ad0dabdac5ce4b6e8ec5d2965fb68a95003ded8dd4986b,793521 bytes. Further exact-source renders/reuse verified archives needed for EN and adjacent history where material.

## Exact integration Common XSD files read at parent

All declare optional IBIS-IP.int and documentation seconds, negative early times. Git blobs and line hints:

| Version | Blob | Element/annotation lines |
| --- | --- | --- |
| 1.0 | 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c | 623–625 |
| 2.0 | 8608e3dcd665c197c34da7f6ec6af5a3758da164 | 630–632 |
| 2.1 | 05977c9f86c7c9dd0b48f36a4a4e9be32e94659e | 628–630 |
| 2.2 | 468fee6d177e7185dbcd5d3f90cfb114e29e01ae | 638–640 |
| 2.3 | 0d8926c4063c12de9a5e68b6f0addaab35a55dc1 | 693–695 |
| 2.4 | 1946fd37e29ced605654f49ea3d98cd2fbbdc8e4 | 735–737 |

Upstream release authority not independently refreshed this session. Literal search of semantic, locator and supplemental registries for TimetableDelay / delay in seconds / milliseconds returned no hit; semantic dedup not yet complete. Annotation does not enforce unit in XML. A numeric value120 could denote two minutes or two hours; no automatic conversion, rejection or provider verdict from value alone. No new executable instance controls run. Provisional classification: historical documentation/annotation unit conflict, likely documentation correction by V2.0; intentional semantic change versus editorial correction remains open, not proven by unchanged type. No runtime change or new probe. Preserve prior counters.

## Recovery

Inspect pinned V2.3 fallback and handoff on this commit, verify actual archive hashes and images before claiming visual evidence. Complete EN historical original reuse/fallback, DE publication applicability, V2.0 history, later adjacent evidence, exact authority and semantic dedup before final disposition. No supplemental ID yet. Then unsignedInt ErrorCode and VDV-Mitteilung3002 before JIS catalogue transfer. No XSD, SDK, live or ai-mem changes.
