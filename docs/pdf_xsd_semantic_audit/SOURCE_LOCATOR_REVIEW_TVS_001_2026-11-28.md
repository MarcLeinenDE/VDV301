# Source locator review — TVS-001

Date: 2026-11-28. Parent 41a3156b0f9b46c550f03ee58cb1c8b24f4c0c1f. Existing frozen finding ID; no new credit. Preliminary evidence, not terminal review.

## Verified handoff and identity
TSM-003 terminal HEAD and four successful gate jobs 46194951600 / 46194951661 / 46195093991 / 46195093981 verified; ai-mem PR 414 merged and snapshot F-20261128-024 present. Frozen inventory minus source locator entries: 27 missing, first TVS-001. Semantic registry blob 859ee2c886b787c587772151747a4eb276c08e75: likely_xsd_defect / high, unsupported_profile, no_strict_xsd_profile, runtime_match not_applicable. Runtime mapping blob 664c75d3137887562a6d8b8852c6d5a86502f9b1 has no TVS-001 mapping. No change to those decisions in this intermediate commit.

## Direct schema checks
- Official tag VDV-301-2.1: TVS V2.1 f6497e6469b82ee19b185c4de749d13a7ca60bed (matches work); Common V1.0 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c; Enums V1.0 a9bea5bc73003ed91ded8519db06c32c4067831d. No ShortHaul root or type; group lines 14–23.
- Official tag VDV-301-2.2 and separately VDV-301-2.3: TVS V2.2 5a4be2b2ba66860f035777ec0458dba0790880e1 (matches work); Common V2.2 468fee6d177e7185dbcd5d3f90cfb114e29e01ae; Enums V2.2 2a23b512379b18e8f122ac1272cef8229fb86283; no ShortHaul. Work V2.3-named candidate b17591c5b067254dd3e2260f3ef2acd2e18394a9 likewise no ShortHaul; not an official release.
- Upstream master TVS V2.4 blob 291f41518fd48cd9dcc9f285cf9b5fec7dd72159: global response at line 8, group lines 15–24 omits it, response structure 27ff and data structure 33ff exist. Includes Common V2.4 (404 on master) and Enums V2.2 2a23b512379b18e8f122ac1272cef8229fb86283. Official tag VDV-301-2.4 lookup 404.
- Selected candidate/integration TVS V2.4 34b18b8c874e325dd923b366a72bb0ebee32e59e: same omission and same global declaration and types; includes Common V2.4 1946fd37e29ced605654f49ea3d98cd2fbbdc8e4 and Enums V2.4 2afed8cf23afa91db92b0f043cc5b4ad428b0f25. Common includes same Enums. Exact candidate closure only; upstream compile not claimed.
- Historical EV115 tool 2f2fc8ad2a6d3180a3dc961b8de55ecae2c5c6d7 inspected; it includes static inventory and positive standalone error branch. No fresh execution in this intermediate review. Potential disproof: group not necessarily normative endpoint list; group omission is not absence of global root and must not imply HTTP failure. Need targeted group-derived inventory and standalone validation distinction.

## Visible body and fallback
Live original V2.4 screenshots: printed p10 §2.2 German operations list explicitly includes GetCurrentShortHaulStops; p17 §3.14.1 has no request structure and §3.14.2 Table 12 defines response and Table 13 defines data. These live images alone do not prove source byte identity. V2.4 p12/p18 and V2.1–V2.3 p10/p12 screenshot requests failed (cache miss or HTTP error). Historical render runs 33249247106, 33255450850, 33258612417, 33265061000 now return empty artifact lists; direct download of 9718391355 returned 404. Direct local VDV source download failed. The earlier 2026-11-25 review reports archival hashes but cannot substitute for unavailable bytes. Request exact byte-pinned fallback via existing workflow for V2.4 first. Pins unchanged: V2.1 676c05d7615f2f2ce95ec4eb085428cb0c970a4226809566e8968200df69988d (752652); V2.2 1915a1b12c24386e9a8ab5638fd88af6a442b5e42586b7b2d48f03e9a4205083 (785931); V2.3 74d9fd279e13f2661be24319c414ef9128b61c8fc6f30ea62b63f92f94ddbff4 (404383); V2.4 e7caca3de444b3eca15d539572cd4b896e56e5bb608b4827211b51be0ad56c51 (864860). Need visual predecessor/affected and release boundary verification before completion.

No XSD, runtime, semantic/source/body/boundary registry or progress changes. Resume instructions in CURRENT_STATE.json.

## Fresh V2.4 pinned evidence
Run 46195966982 SUCCESS; handoff 46195967096 SUCCESS on 1c3a1d17cd320570fa52ba42d2a79e763c928949. Artifact 15284090445 independently rehashed ZIP 470408e5c909e8c93fff3af36c6177b16c4e3e34bbea2bacf7f9a71be93dbbff (868992 bytes), ZIP CRC PASS; manifest source exact e7caca3de444b3eca15d539572cd4b896e56e5bb608b4827211b51be0ad56c51 / 864860, all five PNG SHA256 and size checks PASS. All five pages visually inspected locally, 160dpi:
- p4 bilingual foreword: new short-haul operation explicitly requires XSD 2.4. PNG 8d19b44ba9327064e6c2801a0fccba83d0512f0a0564c8edcd835e36833e3edc (114925).
- p10 §2.2 Funktionen und Aufgaben des Dienstes: last operation GetCurrentShortHaulStops. PNG f6a79f6ab36e1f530d30eeda3db7fc0cc17d0aa51f2e4533f1776505d1e208d4 (253751).
- p12 §2.2 Description of Ticket Validation Service: same last operation in English. PNG 24d6a23513395761ef5a023ca2d0b8257ef0a1d40171546bf8e6e39b29b2c669 (226070).
- p17 §3.14 GetCurrentShortHaulStops, §3.14.1 Request (no request structure), §3.14.2 Response, Table 12 response choice, Table 13 CurrentShortHaulStopsData. PNG d69e3444a670beb44f6e21369da584fcb741016223b07058e66dba7b67ac4dd2 (190348). Table 13 NMToken error separate DRTVS21-001, not TVS-001.
- p18 §4.3.1 Funktionale Erweiterungen / Functional Upgrade explicitly introduces the operation in V2.4 in both languages; PNG 3215546f191ba36670a44b54572048a9a84adaed5dd5fcd89eb5dc21ca5f4841 (166543).
- Indexed official VDV catalogue https://www.vdv.de/ip-kom-oev.aspx checked 2026-11-28, lists V2.1, V2.2, V2.3 and V2.4 only; no earlier/later dedicated edition identified. V2.1–V2.3 extracted text search for exact operation name negative in each; pending visible pinned predecessor render. Historical EV115 run 33265239836 job 99134041204 independently confirmed completed SUCCESS; not new execution.

Requested TVS_V2.1 exact-byte pages 4,10,12,17; expected source 676c05d7615f2f2ce95ec4eb085428cb0c970a4226809566e8968200df69988d (752652 bytes), based on parent 1c3a1d17cd320570fa52ba42d2a79e763c928949. Pending run/visual verification.

Requested TVS_V2.2 exact-byte pages 4,10,12,17,18; expected source 1915a1b12c24386e9a8ab5638fd88af6a442b5e42586b7b2d48f03e9a4205083 (785931 bytes), based on parent 6f386982d1685edb3b5c8c345b504135a9b684ee. Pending run/visual verification.

Requested TVS_V2.3 exact-byte pages 4,10,12,17,18; expected source 74d9fd279e13f2661be24319c414ef9128b61c8fc6f30ea62b63f92f94ddbff4 (404383 bytes), based on parent fe4e9657c82f5c7d49643f0c2cf40a469ed8a100. Pending run/visual verification.

## Predecessor verification (completed)
Fresh fallback jobs SUCCESS: V2.1 46196177937 / handoff 46196177854; V2.2 46196186495 / handoff 46196186476; V2.3 46196195171 / handoff 46196195211. Exact PDF pins unchanged. Independent ZIP SHA256 and CRC, manifest source identity, all PNG sizes and SHA256 verified.

| Version | Artifact | ZIP SHA256 | Bytes |
|---|---|---|---|
| V2.1 | 15283871674 | e6afacd1a41905d5baf7030f9ba45704e711fb7eabb8de644cd193cde529ad82 | 619350 |
| V2.2 | 15283831341 | ef7c600900541abd6491b2fb38a2e8d420daa39e330dcb5a2255f1911193d101 | 649608 |
| V2.3 | 15283757726 | fcf319025f851385e0fb043ad259446fa67eec7a7281839b5b93e1076fd49443 | 700376 |

Visually inspected pp10,12,17 of each predecessor. German §2.2 and English §2.2 lists end with RetrieveTripData; actual last technical §3.13 and Table 11 on p17, no ShortHaul. Other requested predecessor pages hash-verified but not visually inspected; no findings claimed from them. In total 19 PNGs hashed, 14 visually read across four versions. Key inspected page SHA256:
- V2.1 p10 415cecca6689e18dd4c61228de31a3268fe06d78e6039e330621c88251e4eb82; p12 c447fc96cf391e8d841e21806bd54d4b3080f4f99c50b5f059a846f77ca9381c; p17 599b5aabcc7c4194a065a8428d42760695d6661b57da5088be7c9acd6ff128e3.
- V2.2 p10 7f187fb80a566076cde8ab6fc502d34270f8d4d2ea3db637e3fccd433a51e733; p12 ec19bdbe9a4778b552bfc116887dac8f493ebe44e7232266d85e7f804635c321; p17 b155ea9efb6e7b078ef896d642b8b7299fc84c48367e4e2b9213af3b73fae2b9.
- V2.3 p10 59c10b2332b40bda6ee2474c277b1919bf2f6eaa00c463f6410efb41c9cc0f29; p12 9511137e942171271adfc6ed856a0df6586d1f1b313739b5f4e4f061ba58e5b0; p17 6142ba95c7b240e6989a737d777dfa65d79e0ca09bfc3b701a8174567a6b943d.

## Conclusion and pending executable controls
V2.1–V2.3 nonaffected. V2.4 first and last available affected candidate/integration schema context. Official PDF introduces the operation; upstream master and candidate both omit its existing global response only from the group. No official V2.4 release tag; upstream Common V2.4 missing; no later dedicated publication identified. Existing likely_xsd_defect/high; unsupported_profile applies to strict official V2.4 authority, not selected complete candidate; no runtime matcher or inference of absent HTTP endpoint.
Targeted EV115 regression added for exact global inventory, standalone data/error/invalid shape, synthetic six-member group and rejected insertion at all seven positions; predecessor rejection checks exact service blobs (V2.3-named candidate separate from official V2.2 route). Group wrapper test-only. No XSD mutation, runtime implementation or live device test. Execution pending. Canonical source/body/boundary registers still unchanged (165/192); next commit must synchronize them after checking regression, then full and final gates and reviewed memory milestone. The first attempted atomic register write hit connector call limit before branch update; no branch changes resulted.

## Canonical register integration
Source locator, body verification and boundary registers updated to 166 entries; mirrored CURRENT_STATE and SDK manifest, pending full gate. Semantic and runtime mapping registers retained byte-identical; current DE/EN diagnostic already preserves strict official/candidate distinction. No additional finding ID; no terminal credit or memory update until gates pass.

## Full gate coverage correction
Substantive register commit e311bfb84cae6e67167e88bfb43c3200952f01a1: schema gate 46197061003 SUCCESS, handoff 46197061033 SUCCESS. Artifact 15284172162 SHA256 70c65faf67e098b9d711febee6600f610cccec013e04547d5c312be5f72948a4, 64512 bytes, independent ZIP SHA/CRC verified; 24 CSV exit codes 0. Archive inspection disclosed EV115 not part of original gate; do not treat new tests as executed. Extend existing schema workflow with permanent EV115 check, path trigger, log, CSV row, status file and failure propagation. New 25-check run and final handoff required. No runtime or XSD changes.

## Executable evidence and substantive gate closure
TVS-001 likely_xsd_defect/high; no strict official V2.4 profile, selected complete candidate standalone valid. V2.1–V2.3 nonaffected, V2.4 group omission confirmed upstream master and candidate. 19 PNG hashes, 14 visible pages. Original 24-check gate 46197061003 passed but EV115 absent; permanently added as 25th fail-closed check. Substantive expanded schema gate 46197197038 and handoff 46197197009 SUCCESS on 693df688e436ead216500e22d7e09f3366eb7519; artifact 15283983139 ZIP SHA256 b1bee13d11b2d18ac3ef6e3057810a6945ffc6b0b95f4bf43f976b1b80420a5e independently verified, 25/25 CSV and status files zero, 28 new TVS001-inventory and 59 total EV115 OK. Synthetic group not wire protocol; no runtime matcher or XSD changes.
Candidate data and error branches valid standalone, empty invalid; complete six-member synthetic group valid, ShortHaul insertion at all seven positions invalid with decisive element-specific diagnostics. Exact older selected schemas reject unknown standalone root (V2.3 official tag uses exact V2.2; V2.3-named candidate separate). Existing semantic classification/runtime non-applicability retained. All canonical counts 166/192, 26 remaining. Final schema and handoff gates and reviewed ai-mem milestone to be checked before TVS-002.

## Terminal handoff recovery
Attempt 7293635c7ed29c08663d1c3418041570beed1404 failed separate handoff run 46197333932: `substantive commit uses recoverable gate_pending`. Cause: report changed together with terminal state and SDK manifest. Restore gate_pending in forward commit; no force push, no validator weakening; after new full and handoff success finalization changes only CURRENT_STATE and SDK manifest. Prior substantive artifact and test success retained. This failure is a workflow-form error, not a schema finding.
