# VDS-008 source locator and version boundary review

Status: gate_pending, 2026-11-29. Starting terminal HEAD 306109378cdb363a93c1904b3fe415be72f40b48; VDS-007 final schema 46267119234 and handoff 46267119222 SUCCESS, ai-mem PR #459 merged. Pinned renderer requests 8efd0dfcd66cf46512b1de0b1bbf2ec6af98a484 / 3afa717796e1c9580aa57fc3b5bcd5883381fbb1; handoff 46268616758 / 46268623988 SUCCESS. Live screenshots for abbreviation pages returned cache miss; established pinned-byte fallback succeeded.

## Original pages

Both ZIP SHA256 matched GitHub digest, ZIP integrity clean, render manifest source SHA256 and size matched canonical pins; all five PNG hashes and sizes verified. 160 dpi; five original pages visually read, not exhaustive.

| Source | Run / artifact | Source SHA256 / bytes | ZIP SHA256 |
| --- | --- | --- | --- |
| VDS V1.0 | 46268616742 / 15313235992 | 9280cc239cf71bb158ab5941b522a2c4c822420e07ed44f4d4111d9689418480 / 1202943 | b77b6c7740808f41d100e90f4509b33f0bbd63afbe90e4561889ab4373729dbe |
| VDS V2.0 | 46268624009 / 15313405701 | c287df20d8225af2afcd37dfdb487eb4922b89ce78c287da91745d12b410c8a2 / 903444 | 4e40a476c5696b32a659d4676459f1d885d25c62697ac90828484ca17f73f21a |

| Source / printed page | Actual visible body | PNG SHA256 |
| --- | --- | --- |
| V1.0 p7 | Abkürzungen / Abbreviations; RTP Real Time Protocol; SOA Server Oriented Architecture | 609a56b0160ccbfb15f43e71d1dc2c6ec4a3dedfda23c916e8c5f4eb2281de2c |
| V1.0 p20 | Services and Applications; correct Service Oriented Architecture (SOA) in English prose | 79e7be2cbe923adf8a9b347531c520d2b7b0fb3ff845f00cb98528438c4ef919 |
| V1.0 p36 | §3.3 Adressing and protocols; repeats Real Time Protocol (RTP), distinguishes RTSP | 7f390588901b64735967882ff6dfde8b7c9199054a86bd1d8b5633f4f080330f |
| V2.0 p6 | Abkürzungen / Abbreviations; same two incorrect expansions | 39a90c6f18347bd47b7e389a48738a8ae8a42bb0fd04f07cea7e0a7ba375b871 |
| V2.0 p10 | §2.3 Adressing and protocols; same RTP error in prose | c472521203f5176bc36eea288340ee5635a77394aa6b2b942082004c343bba81 |

No numbered table caption on the shared abbreviation lists, one English expansion per term under bilingual heading; not independent translated DE/EN tables. Both protocol paragraphs English. V1.0 p20 is a positive same-document SOA control. The RTP error is not confined to the lists. No new finding identity for repeated prose occurrences.

## External definitions and disproof

RFC 3550 (July 2003), title and p1 Abstract, https://www.rfc-editor.org/rfc/rfc3550.html, checked 2026-11-29: identifies RTP as the real-time transport protocol; distinguishes RTCP, explains real-time audio/video transport without QoS guarantees. OASIS Reference Model for Service Oriented Architecture 1.0, OASIS Standard 12 October 2006, §2.1 and glossary, https://docs.oasis-open.org/soa-rm/v1.0/soa-rm.html, checked 2026-11-29: Service Oriented Architecture (SOA). Both precede the 2017/2019 VDS editions.

Strongest counterhypothesis: intentional VDV-specific expansion or different protocol. VDS itself uses correct SOA on p20; both protocol paragraphs describe RTP and RTSP separately for real-time video data. No distinct alternative protocol identity inferred. External standards supply terminology, not proof of blanket adoption, a specific RTP version/profile, UDP-only transport, RTCP applicability, QoS obligation or OASIS conformance. Apply EXTERNAL_PROTOCOL_STANDARD_AUTHORITY.md separately for any executable protocol requirement.

## Scope and SDK

Official catalog https://www.vdv.de/ip-kom-oev.aspx checked 2026-11-29 lists VDS V1.0 and V2.0 only, both affected, no listed predecessor or corrected successor. Retain confirmed_pdf_defect/confirmed, info, runtime_match not_applicable. Existing VDS-001 official PDF / unresolved V1.0 XSD boundary and exact V2.0 release closure remain unchanged; XSD loci not applicable to this terminology-only claim. No new XML instance test, no production matcher, no XSD change. Keep scope VDS only; other services' terminology must be independently assessed, not extrapolated. Next VLS-001 only after full gate, terminal handoff and memory milestone.
