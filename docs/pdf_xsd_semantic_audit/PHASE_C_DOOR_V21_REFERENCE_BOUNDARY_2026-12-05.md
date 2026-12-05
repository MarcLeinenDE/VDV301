# Phase C — DoorStateService V2.1: visible reference-list boundary and Common V2.1 comparison request

2026-12-05. PHASE-C-DOOR-V21-TRANSFER-17. Exact parent 347551e850a8f9994458ffedc0a0d874a7047fbc, pinned renderer 47525469034 SUCCESS, depth-2 handoff 47525469054 SUCCESS. Intermediate evidence checkpoint only; no canonical inventory, duty, group, finding or XSD changes.

## Original references, not inferred from document numbering

DOOR_V2.1 official VDV 301-2-15 07/2018, pin 7413c99f2910f125947213561658ae9c808952d5b57700d155b939c899de26e8, 851513 bytes, 16 physical pages, original source pin run 33241913638. Fresh downloaded archive 15935231502, 143956 bytes, independently computed SHA256 e4d5312d49fe294bf05980203d23ac303656df573c0f93bd7a91f227d93033e4 matches GitHub metadata; CRC clean. Manifest source ID/hash/size matches freshly fetched canonical pin. Both requested PNGs independently read and decoded, bytes/hash/dimensions match manifest; both actually opened visually:
- p14, 116984 bytes, 1324x1871, SHA256 892be74057f47bfa951a5359c99ed035298f3e700e587fd5ebc2a9b8010ce534.
- p15, 51070 bytes, 1324x1871, SHA256 a0452ba859ad25398949fc3fb5257a14a8878a9593d8f565d652f27294aaf73f.
Raw PDF not locally rehashed; runner verified source pin. Combined ten distinct Door original pages p1,7–15, not a full sixteen-page reread.

Printed p14 actual heading Regelwerke – Normen und Empfehlungen / References:
(1) CEN/TS 13149-7, FprCEN/TS 13149-7:2015, IP-based in-vehicle networking architecture.
(2) CEN/TS 13149-8, CEN/TS 13149-8:2013, physical layer for IP communication.
(3) VDV 301-1 IBIS-IP Teil 1 Systemarchitektur, no edition/version given in reference.
(4) VDV 301-2 IBIS-IP Teil 2 Schnittstellenspezifikation, no edition/version given in reference.
(5) VDV 457 Automatische Fahrgastzählsysteme, 04/2018 (Version 2.1).
Bilingual XSD download reference points to www.vdv.de/ip-kom-oev.aspx. No separate Common 301-2-1 bibliographic entry or explicit Common edition on p14. The VDV457 version is not a statement of Common or Base version. The CEN and VDV457 contents were not fetched/reverified here; no requirement imported from title alone. p15 actual Impressum, no technical requirement.

Actual Door p10–11 references to Common §§2.23/2.24,2.54/2.55,2.60/2.61 remain the decisive local reference evidence; the general bibliography does not establish a version-exact mandate. Working hypothesis: 07/2018 Common V2.1 is the documentary target because the cited chapter numbering matches current canonical CE-025 locators for §§2.54/2.60, unlike original 05/2017 Common §§1.51/1.52,1.57/1.58. Exact body comparison still required; distinguish documentary target from explicitly specified edition. Contemporaneous Base V2.1 §4.1.3 already reopened; use as same-edition convention hypothesis, do not claim express bibliography version. Preserve actual upstream tag-matched selected XSD V1.0 dependency closure. No latest-wins.

## Historical source checks and fresh render request

Reopened canonical finding_source_locators_v0.1.json, CE-025 current verified Common V2.1 p30 §2.54 Table54 and p32 §2.60 Table60. Old historical SOURCE_LOCATOR_REVIEW_CE_025_2026-09-29.md gives conflicting section/table numbers (p30 §2.55 Table55, p32 §2.58 Table58); preserve historical evidence, use actual visible body and current registry rather than copying old summary. Not a new finding or scope change. Existing DRCOM10-007 current locator p36 §3.10 Table74 DoorOperationStateEnumeration. Historical run 33393002497 / artifact 9758203545 no longer listed by GitHub at this check; cannot count an old archive as freshly reopened. Historical deep_read/COMMON_V2.1.md records recovered official source 07/2018, pin run 33608210402, artifact 9837875704, 48 pages, choice alignment. Its earlier evidence is not a substitute for this independent body comparison.

Fresh source COMMON_V2.1 exact canonical pin a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32, 1274051 bytes, https://www.vdv.de/301-2-1-sds-v2-1-commonstructure-enums.pdfx. Request p1,20–22,30–32,35–36 to capture cover, actual cited door and subscription structures plus enums (page ranges selected from existing nearby historical navigation; actual body authority only, extend if needed). Verify archive metadata and all requested pages; compare against literal Door references, exact selected Common V1.0 and comparison Common V2.1 static declarations previously reviewed. In particular test whether later document ErrorCodeEnumeration actually contains OperationNotSupported, and whether both immediate response tables remain a choice without Heartbeat. Do not equate compatible local type shapes with identical dependency pool. Then review applicable Base V2.1 transport/subscription/callback conventions (not only p53). No fabricated callback ACK, scope, group-duty trigger or inferred actual provider support.

Preserve prior 8 documented Door operations with DRS-001 copied row correction, 2 complete groups and 2 distinct RetrieveSpecific, all historical IDs and current counts 7/39 XML profiles, 200 operations, 166 reviewed, 156 individually classified, 44 unresolved, 42 canonical groups, 192 historical records, zero auto probes. No simulator implementation, external action or new device test. SDK-TOOL-001 provider-first, SDK-CLIENT-001 deferred. No ai-mem update before gated milestone.
