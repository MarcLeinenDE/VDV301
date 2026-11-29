# VDS-005 source locator and version boundary review

Status: gate_pending, 2026-11-29. Starting terminal HEAD 921e8d62c6558180b30609fedabef71fc3151c42; final VDS-004 schema 46253591625 and handoff 46253591622 SUCCESS at exact HEAD, ai-mem PR #444 merged. Classification confirmed_pdf_defect, editorial_residue, info, runtime_match not_applicable.

## Pinned original source and visible body

Re-downloaded four archived render ZIPs and independently verified SHA256, ZIP integrity, every one of 17 PNG SHA256 and byte sizes, and the source SHA256/size against canonical pin registry.

| Run | Artifact | ZIP SHA256 | PNGs |
| --- | --- | --- | --- |
| 46230392382 | 15296749325 | 2c980d9bc3faf8e9010f57bdc1905bdcf9f0fbb2afb324f6533805e542881de3 | 7 |
| 46236823105 | 15300452299 | 15cb471cfda4edb9b2ec604d05487b0bfcd713d932cfd19b5a945be93a9ade78 | 4 |
| 46245925566 | 15302904932 | 3f4c2047ba61080156c51dfd37709dfdee082106179f05e5326020cce6b966df | 3 |
| 46246080216 | 15304220277 | 47c491708f991b98d06bf0c17355e5a1cb07a84850813ef2711f2cf2be002329 | 3 |

Source pins: V1.0 9280cc239cf71bb158ab5941b522a2c4c822420e07ed44f4d4111d9689418480 / 1202943 bytes; V2.0 c287df20d8225af2afcd37dfdb487eb4922b89ce78c287da91745d12b410c8a2 / 903444 bytes. Archived original pages visually read for this review:

| Page | PNG SHA256 |
| --- | --- |
| V1.0 p37 | aafff98fc2f6712967d59561bb83a77326e4b391a01e962193a78c215098a0ac |
| V1.0 p38 | eb98b18892420a7ffd721a54b4e3d135c29c05c89627499cbf4ea5772f1f87ae |
| V1.0 p39 | 4882aa9ad95400e666dddbcccb5c843c7dc59ced33ef816bf33398dcc83908ec |
| V1.0 p42 | 6680b622db8b64512bfe0895d4bd8c8ae59954c0ac4e5d603801ecbfedf36732 |
| V2.0 p11 | 7122054172c92b5d2241b7f5b6e00579bfcae0f14238083bff45a69074f6e8de |
| V2.0 p12 | f4d6cbef54b23d39a37b7e5debae0fd711cf0b3cc7380eef3b7bea2cef43da79 |
| V2.0 p15 | 6afa77f84bbc71d92ad48502063dae65e6a7685db2cbe7e9014407b11fefad3c |

Seven visible literal failures in five reviewed sections; exact token: Fehler! Verweisquelle konnte nicht gefunden werden.

| V1.0 body | Count | V2.0 corresponding body | Observed change |
| --- | --- | --- | --- |
| p37 §3.5.2 Identification of VideoDisplayService | 2 | p11 §2.5.2 | Parenthetical two document references removed; general VDV 301 reference remains |
| p37 §3.5.3 DeviceManagementService and Error Handling | 1 | p11 §2.5.3 | Sentence referring to Section 9.3.1 and missing document removed |
| p38 §3.5.4 System start/stop procedure, bullets 3 and 5 | 2 | p12 §2.5.4 | Both chapter 9.3.1 reference clauses removed |
| p42 §3.6.5 Structure of Operation - SubscribeDisplayState | 1 | p15 §2.6.5 | Chapter 10.51/10.52 reference sentence removed; general VDV301-2 structure reference remains |
| p42 §3.6.6 Structure of Operation - UnsubscribeDisplayState | 1 | p15 §2.6.6 | Same removal |

V1.0 p38–39 §3.6 actual Table 5: Operations of IBIS-IP VideoDisplayService (caption p39), V2.0 p12 §2.6 actual Table 1 with same caption: same four generic SubscribeRequestStructure, SubscribeResponseStructure, UnsubscribeRequestStructure, UnsubscribeResponseStructure.

## Disproof and scope

The tokens are visibly printed in original page images, not text extraction/OCR artifacts. V2.0 removes the broken reference clauses; it does not restore specific chapter targets. Do not invent missing reference identities or infer routing, XML, subscription callback or HTTP obligations. Both editions contain one common English technical body; the German literal Word error is embedded in that body. No separate DE technical version. VDS-001 verified catalog (same date) contains only V1.0 and V2.0, no earlier/intermediate/later publication. V1.0 first/last affected; V2.0 first non-affected correction boundary. Earlier semantic entry included V2.0 as documentation-only corrected evidence; remove it from affected version_scope and keep as explicit correction_boundary_not_affected locator and boundary lane. Preserve historical snapshots in Git. V1.0 exact strict service-XSD authority remains unresolved; V2.0 exact official release provenance previously verified in VDS-001/004. No XSD locator or new XML instance test needed because the specific fault is purely PDF navigation and no change of validation behavior is asserted. No runtime mapping before or after; bilingual info diagnostic refined. All-page/all-figure review not claimed; these seven occurrences are the reviewed finding scope.

Full audit and handoff gates pending; only after terminal closure VDS-006.
