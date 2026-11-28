# Source locator review — TVS-001 (in progress)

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
