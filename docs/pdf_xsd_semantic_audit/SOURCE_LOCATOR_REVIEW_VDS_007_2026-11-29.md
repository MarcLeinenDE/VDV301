# VDS-007 source locator and version boundary review

Status: gate_pending, 2026-11-29. Starting terminal HEAD 3c82c13a5987c99d31074388eeb4eeb3f2539ad6, VDS-006 schema 46264207865 and handoff 46264207834 SUCCESS; ai-mem PR #450 merged. Corrective handoff 46266117720 SUCCESS at a41cfed1cbcc6f12a74bcc9e9077bb9eaa01f09a after initial render-request pending_block length failure (minimum 12 characters). No register changes in render-request commits. All five render runs succeeded.

## Pinned original source review

All five new ZIP archives independently matched GitHub digest and ZIP integrity; manifests checked against exact canonical source SHA256/size, all PNG SHA256 and size verified. All five pages visually read, 160 dpi. Live screenshot cache miss and local DNS failure; old render artifact lists empty, so established fallback used.

| Host | Printed page | Run | Artifact | ZIP SHA256 | PNG SHA256 |
| --- | ---: | --- | --- | --- | --- |
| VLS_V1.0 | 45 | 46266038165 | 15311499881 | e3e6b3da8a39af81d7a2404bfc0f4192f9ff7662c74dccc5ed032ca7e0ba5273 | c977b773823979c09cb062c18f58595e04b777dd6417b538573ccf2128af3f4e |
| VLS_V2.0 | 41 | 46266055839 | 15312575999 | 6945eaf8d01b7abc1eefcebd1d3a99477a4fa17cf559cb49649cfe96147f7c26 | f17557335765c1cc20d2eaf1461e561070a9f32f406a8369510f7f362c5dbf64 |
| VRS_V1.0 | 51 | 46266046603 | 15311992811 | 8d2ecd09522c77c187d77017dfcd07d06fe8f864688c50ff328a21e7ba200084 | f2de986e58a7d8548ab0ab0c6a84c9713c057ba6ec8bf9165217b3088f80670b |
| VRS_V2.0 | 25 | 46266064423 | 15312162416 | c3fceac568102b4496ae7bc653b3e4fefc4ab9ce72120e706b51c535422953d0 | 289cf3e86fc518e11c47103d3112449792c3481a03ef92deee02c272cfe2b520 |
| VRS_V2.4 | 28 | 46266073018 | 15311594298 | ff3645bfb4d8892637e40f28e5f152c57f3e99dba8982085e915058f7289fc4f | 08a7d054ca2915d2bfb4d6754e36ffe1525a759e3577600e13896555b7eb3eba |

Every original page shows heading Regelwerke – Normen und Empfehlungen / References, reference (7), VDV 301-2-13. DE literal version suffix `v1.1 1.0, 05/2017`; EN `v1.11.0, 05/2017` (visibly concatenated, not text extraction). Both tracks inconsistent. The same referenced May 2017 publication is carried forward, not a new referenced service release. Neighboring reference (6) also carries separate service-label anomalies; retain separate existing finding identities, no new count for these.

VDS identity archives reused: V1.0 run 46230392382 artifact 15296749325 ZIP SHA256 2c980d9bc3faf8e9010f57bdc1905bdcf9f0fbb2afb324f6533805e542881de3; V2.0 run 46236823105 artifact 15300452299 ZIP SHA256 15cb471cfda4edb9b2ec604d05487b0bfcd713d932cfd19b5a945be93a9ade78. Both archives and all eleven PNG hashes/sizes verified. Five material pages visually re-read: VDS V1.0 p1 (title/date, no standalone service version), p4 bilingual foreword, p44 §5 Versionshistorie / Version History empty; VDS V2.0 p1 explicit V2.0 and p4 bilingual base compatibility 1.0/2.x. Official VDV catalog https://www.vdv.de/ip-kom-oev.aspx checked 2026-11-29: VDS V1.0 and V2.0, VLS V1.0 and V2.0, VRS V1.0/V2.0/V2.4. V1.0 label from catalog, not from explicit version on cover. Ten original pages visually checked, not exhaustive.

## Active disproof and authority

Strongest counterhypothesis: an independent VDS V1.1 publication or separate service-vs-base version convention might explain the labels. Catalog/title/date/reference (7) align on the May 2017 target, no separate V1.1 listed. VDS V1.0 empty history and V2.0 explicit cover distinguish base compatibility from service version. Upstream VDV-301-1.0 tree f5b53785f703e898632603eec3bfa3555a79fdba contains 12 XSDs, no VDS service file; exact VDV-301-1.1 tag ref returned 404; upstream master tree 14880bb33beec5c5dffe96315b730bd6c094a585 has only VDS V2.0 named service XSD. Full upstream tags collection endpoint unavailable; no claim that unpublished drafts or any unobserved historical material never existed. VDV-301-2.0 official tag tree and work branch exact VDS service fcfdadd3b62a584370cae326004050b4dc832e23, Common 8608e3dcd665c197c34da7f6ec6af5a3758da164, Enums 27e3c183b00381d959622d13c10543123af8eef6; service includes Common and Enums, Common includes Enums, Enums no include. Existing VDS-001 unresolved V1.0 strict schema boundary retained. No V1.1 route or alias inferred. XSDs of the referencing hosts are not relevant executable authority for a bibliography error. No new XML instance case or runtime implementation.

## Scope and classification

Confirmed documentation-only version-label inconsistency in the references to VDS 05/2017 (catalog V1.0). Both language lines in all five host publications carry the inconsistent label: VLS V1.0/V2.0 and VRS V1.0/V2.0/V2.4. The dedicated VDS V1.0 cover gives title/date, not standalone version; p44 history is empty. The VDS V2.0 cover explicitly identifies V2.0. No separately published VDS V1.1 or exact official VDS V1.1 schema was found in checked public sources. No profile alias, runtime matcher, XML acceptance claim or XSD mutation.

First/last affected host VLS V1.0/V2.0; VRS V1.0/V2.4 with V2.0 materially adjacent also verified; no other editions listed, no corrected host successor identified. VDS V2.0 is evidence-only distinct successor; not a correction of neighbor references. One historical finding identity VDS-007, one new locator slot, no independent defects counted for persistence. Retain confirmed_pdf_defect/confirmed, documentation-only warning, runtime_match not_applicable; refine DE/EN diagnostics. Full schema and handoff gate pending; only after terminal closure VDS-008.
