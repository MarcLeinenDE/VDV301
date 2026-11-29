# VRS-009 source-locator and version-boundary review

Status: **gate_pending — original body and version boundary verified; full gate pending** (2026-11-29).

Starting terminal HEAD c46820968c5e2603931b91cc22f1f45bc6f9087a, 189/192. VRS-008 final schema 46317755713 and handoff 46317755664 SUCCESS at exact HEAD, ai-mem PR #518 merged. Canonical classification confirmed_pdf_defect/confirmed, documentation-only warning, runtime_match not_applicable; no runtime mapping entry.

## Exact pinned original evidence

Seven reused ZIP archives independently matched historical SHA256 digests, ZIP CRC integrity clean, source SHA256/size matched canonical pins, all 28 PNG hashes, sizes and dimensions matched manifests. Thirteen material pages visually reread.

| Source | Run / artifact | ZIP SHA256 |
| --- | --- | --- |
| VRS V1.0 | 46266046603 / 15311992811 | 8d2ecd09522c77c187d77017dfcd07d06fe8f864688c50ff328a21e7ba200084 |
| VRS V2.0 | 46266064423 / 15312162416 | c3fceac568102b4496ae7bc653b3e4fefc4ab9ce72120e706b51c535422953d0 |
| VRS V2.4 | 46266073018 / 15311594298 | ff3645bfb4d8892637e40f28e5f152c57f3e99dba8982085e915058f7289fc4f |
| VLS V1.0 | 46273027981 / 15314776920 | a19c6f3228446a6ec7716b93963c9aa8786caf1ef56eec99a55a27995e8509ae |
| VLS V2.0 | 46273220276 / 15315575244 | 5eb060682eaf00c9932eada65b6177c48d05a323b7679407b5c965495127c083 |
| VDS V1.0 | 46230392382 / 15296749325 | 2c980d9bc3faf8e9010f57bdc1905bdcf9f0fbb2afb324f6533805e542881de3 |
| VDS V2.0 | 46236823105 / 15300452299 | 15cb471cfda4edb9b2ec604d05487b0bfcd713d932cfd19b5a945be93a9ade78 |

| Original | Page | PNG SHA256 |
| --- | ---: | --- |
| VRS V1.0 | 51 | f2de986e58a7d8548ab0ab0c6a84c9713c057ba6ec8bf9165217b3088f80670b |
| VRS V2.0 | 25 | 289cf3e86fc518e11c47103d3112449792c3481a03ef92deee02c272cfe2b520 |
| VRS V2.4 | 28 | 08a7d054ca2915d2bfb4d6754e36ffe1525a759e3577600e13896555b7eb3eba |
| VLS V1.0 | 1 | af9012e753297ae9dd3ec3203b5456a8d37076aa4696fd1471d35f9c36db5bd3 |
| VLS V1.0 | 4 | 28307651a90d1fec50735c97b2dc6a401a099c06380d4c964a474c71c1a8f195 |
| VLS V1.0 | 44 | 1bb37dbc09c4c83c69160cf6a9bb563657c8cce4edeadf13f8d67398cecae306 |
| VLS V2.0 | 1 | f675be8ab3be56d83ea99cb11eaa7a8294a2baec273e8616c9445b333203d6d3 |
| VLS V2.0 | 4 | b29f0394a890288d78f7682275a22199f9752ce7e9d581e1f3e3f7a943dc1af1 |
| VDS V1.0 | 1 | 1ed27a5eb5578962c1e245e9307410118dfd0beca417429f30ca524c161ee8b7 |
| VDS V1.0 | 4 | fe8661f4ccd3e53aa7ad0ef2f4d555f3d17118fe174c5da7658c570858c54df5 |
| VDS V1.0 | 44 | 272365c47dd4ad4489b6466d6b8c1b253b8400e807c319e4b3d3fcec59e50d64 |
| VDS V2.0 | 1 | b57cdc5ceb1f661adb8fec6df14150f9ab57b1ea408edfeb0d821e37f557051e |
| VDS V2.0 | 4 | 0b4d700395b3b3c42531ef2a92f0926ace1649aca598cb35d7aff8dfaa4356b9 |

## Visible body and strongest counterhypothesis

Actual unnumbered heading Regelwerke – Normen und Empfehlungen / References; in all three hosts reference (6) VDV 301-2-11 German VideoLiveService v1.0, 1.0, 05/2017, English VideoLiveService v1.1 1.0, 05/2017; reference (7) VDV 301-2-13 German VideoDisplayService v1.1 1.0, 05/2017, English VideoDisplayService v1.11.0, 05/2017. The last concatenation is visible in the original, not extraction damage. German VLS line is not erroneous. Both target May 2017 covers identify the correct service and number, but do not print a standalone service version; each p44 §5 history is empty. VLS V1.0 German foreword wrong part number is separate VLS-003; English foreword correct. Both August 2019 V2.0 covers explicitly identify V2.0; bilingual p4 forewords refer to compatibility with base VDV301 1.0 and 2.x, not a service V1.1 identity. Official VDV catalog retrieved again 2026-11-29 (https://www.vdv.de/ip-kom-oev.aspx, entries 135–141; cached response possible) lists VLS and VDS V1.0/V2.0 and VRS V1.0/V2.0/V2.4 only. Counterhypothesis of a separate published 05/2017 V1.1 or service-versus-base notation not supported by dedicated titles/dates/catalog/foreword/history and inconsistent bilingual lines. No universal claim that unpublished drafts never existed.

## Exact executable authority and routing disproof

Historical official VDV-301-1.0 aggregate IBIS_IP_V1.0.xsd blob 41289eaed2674a169fdf77a10a2eff293c76d5c4 reread, no VLS/VDS include/declaration; prior exact complete tag tree and all 12 XSD contents VLS-001/VDS-001 remain evidence. Exact upstream VDV-301-1.1 ref returns 404; checked historical master tree 14880bb33beec5c5dffe96315b730bd6c094a585 not truncated, only VLS/VDS V2.0 files. Branch and official VDV-301-2.0 tag contents and blob identities freshly equal for VLS d8c52f5de9ef3f5915524fef12da11eabf0ca041, VDS fcfdadd3b62a584370cae326004050b4dc832e23, Common 8608e3dcd665c197c34da7f6ec6af5a3758da164 and Enumerations 27e3c183b00381d959622d13c10543123af8eef6. Both V2.0 service closures already established; root authority inventory has only their V2.0 official files. Routing overrides have only separate V1.0 unresolved entries, no VLS/VDS alias, document route, historical backfill, legacy root, candidate, integration, context or non-XSD route. VRS-009 runtime_match not_applicable; no runtime mapping entry. Added test-only checks in existing SDK manifest validator for no V1.1 schema file or root-authority entry or explicit V1.1 override, and no VRS-009 runtime mapping. These do not implement a resolver or claim live behavior. VDS-007 shares reference (7) evidence across hosts; no duplicate new defect identities. No XSD, classification, resolver mapping or production implementation change.

## Scope

VRS V1.0 first, V2.0 intermediate, V2.4 last available affected official host; no corrected host successor in checked catalog. VLS/VDS V1.0 actual referenced targets; V2.0 distinct successor context, not corrected VRS bibliography. No affected executable profile. Preserve warning and frozen finding identities; no inferred V1.1 alias/profile or V2.0 substitution. 190/192 recorded, full gate pending.
