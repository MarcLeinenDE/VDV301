# VDS-006 source locator and version boundary review

Status: gate_pending, 2026-11-29. Starting terminal HEAD 74b8c2d56e73677e06bb3269445d7091fa7c3b85; final VDS-005 schema 46260956730 and handoff 46260956693 SUCCESS at exact HEAD, ai-mem PR #446 merged. Classification likely_pdf_defect/high, documentation-only info, runtime_match not_applicable. Do not revive superseded invalid-negative-cardinality premise.

## Original VDS sources

Both archived ZIPs re-downloaded and independently SHA256/ZIP integrity checked; every six PNG hashes and sizes verified, manifests match canonical source pins. V1.0 run 46245925566 artifact 15302904932 ZIP SHA256 3f4c2047ba61080156c51dfd37709dfdee082106179f05e5326020cce6b966df, source SHA256 9280cc239cf71bb158ab5941b522a2c4c822420e07ed44f4d4111d9689418480 / 1202943 bytes; V2.0 run 46246080216 artifact 15304220277 ZIP SHA256 47c491708f991b98d06bf0c17355e5a1cb07a84850813ef2711f2cf2be002329, source SHA256 c287df20d8225af2afcd37dfdb487eb4922b89ce78c287da91745d12b410c8a2 / 903444 bytes. All six pages visually read again.

| V1.0 printed page | PNG SHA256 | V2.0 printed page | PNG SHA256 |
| --- | --- | --- | --- |
| 40 | 5c4ea7880ade00a76f667db92f3e19b8407d1a5912856c419841afd30ba6d1cc | 13 | ecfb9a4e97a9dde12403ea20efcc9b9b8af3cb491aee2f83fad9e5d2c5a64f62 |
| 41 | 492d0423abf67f191fa5222813bae206b33291b90010cba14372d40c0f8e426b | 14 | e73e726254b6be3db2526928daf39b5072df67f13e636fcb5b3150f12ecffbee |
| 42 | 6680b622db8b64512bfe0895d4bd8c8ae59954c0ac4e5d603801ecbfedf36732 | 15 | 6afa77f84bbc71d92ad48502063dae65e6a7685db2cbe7e9014407b11fefad3c |

| Response | V1.0 actual body | V2.0 actual body | Marked row / ordinary peers |
| --- | --- | --- | --- |
| ListViewCapabilitiesResponse | p40 §3.6.1.2 Table 6 | p13 §2.6.1.2 Table 2 | a ViewType -1:1; ViewID 1:1, ViewName 1:1 |
| SetVideoViewResponse | p41 §3.6.2.2 Table 9 | p14 §2.6.2.2 Table 5 | a State -1:1; CurrentViewID 1:1, OperationErrorMessage 0:1 |
| SetNextViewIndexResponse | p41 §3.6.3.2 Table 10 | p14 §2.6.3.2 Table 6 | a State -1:1; OperationErrorMessage 0:1 |
| GetDisplayStateResponse | p42 §3.6.4.2 Table 11 | p15 §2.6.4.2 Table 7 | a State -1:1; CurrentViewID 1:1, OperationErrorMessage 0:1 |

No visible b or other peer choice alternative in any of these eight response tables. Companion enum tables V1.0 Tables 7/12, V2.0 Tables 3/8 list eight VideoViewEnumeration and six VideoDisplayStateEnumeration values; distinct datatype values, not XML element alternatives. SetVideoViewRequest has ordinary rows and is not part of VDS-006.

## Independent notation authority and historical disproof

Recovered raw original base PDFs from archived run 33752224704 artifact 9892036202, ZIP SHA256 263b468f0d5752fa160e7d03e5097482c49e3e56650c8b33d014cc0cf5297030 independently matched, ZIP test clean. Raw VDV301-2_V1.0_DE.pdf SHA256 2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75 / 1790447 bytes; VDV301-2_BASE_V2.0.pdf SHA256 fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 / 2374295 bytes; both match canonical pin registry. Freshly rendered locally from recovered byte-pinned PDFs via PyMuPDF 1.26.7, 160 dpi. Public web text and screenshot attempted for V2.0 p86, screenshot cache miss; local original-byte render succeeded. No claim of new live source download.

| Source/page | Fresh PNG SHA256 |
| --- | --- |
| V1.0 DE p51 | 0cd4d816bf1fb2a93f18c9f73bd855bc855fa883db0cf3cd069724c4e061fbef |
| V1.0 DE p52 | 0c550d701e22e7ab4e8261f7f2393ef1907b65ea9966cd06f472ce3b38a79234 |
| V1.0 DE p53 | efa94671ac04301caf2d90b03f93baa0013b7d80985e49a5e4e5cd1c2b17be00 |
| V2.0 p84 | 4a78df62fad7bf3420cd4595e81e37dc55ce9227898db458f0931a7447bcb663 |
| V2.0 p85 | 165b1791e3a50648d5166fc79a2713d7908306796bb8e95e593739ab7a6a3b6c |
| V2.0 p86 | 15af3dbe7efa3d244935a3afb5e05ef51a6a8bcbaef20f8e33b20391ea2bede3 |
| V2.0 p87 | 9913082b4cea665c4064ee22a4641704e0eb64752e63dd9257a2d8ac5c5474a3 |

All seven base pages visually read. V1.0 DE p52 §6.1.3.3 and V2.0 bilingual p86 §6.1.3.3 define leading minus as XML choice, lowercase letter as list of alternative elements, -0:1 as optional choice. V1.0 DE pp51–52 actual Table 5 (caption p52); V2.0 German p84 actual Table 9 and English p85 actual Table 10 (prose refers to Table 9, actual caption used). ContinuousServiceStructure example has a ContinuousMode and b IndividualMode sharing a merged -1:1 cell, each with its own listed enum values. V1.0 DE §6.1.3.4 pp52–53 and V2.0 DE/EN p87 explain enumeration values separately in datatype column or referenced type. Rule predates VDS V1.0 publication. V1.0 EN base pin artifact 11599922558 independently rehashed (62307805577ad921e891c98f2a93de5f78ba67101c6876b1c55111a4b9113858); only p66–68 images, not the notation section, no raw PDF; no fresh independent EN V1.0 base notation claim. Both actual VDS editions have one shared EN technical body; no second translated VDS table track.

## Exact contextual XSD and counter-hypothesis

Service/Common/Enums independently compared on working HEAD and upstream official VDV-301-2.0: service fcfdadd3b62a584370cae326004050b4dc832e23, Common 8608e3dcd665c197c34da7f6ec6af5a3758da164, Enums 27e3c183b00381d959622d13c10543123af8eef6 exact matches. Service simpleType enum declarations L8–17 and L18–29 distinguish allowed values from element choices L43–49, L59–65, L68–73, L76–82. Strongest disproof: perhaps a single choice label intentionally marks selection among enum values or a redundant one-member choice. The original VDV example disproves conflating element and datatype alternatives; redundant one-member choice is not expressly forbidden by notation text, so retain likely_pdf_defect/high, not proven illegal cardinality or inferred intended grammar. The actual choice cell ends after the a row in each VDS table; no invisible grouping across ordinary peer rows assumed. VDS-002/004 already independently establish executable mismatches and EV-103 evidence. No new XML acceptance/rejection claim, hence no new instance test, no production matcher or XSD mutation.

## Scope

VDS V1.0 first and V2.0 last available affected publication per VDS-001 checked catalog, no earlier/intermediate/later publication, no correction identified. V1.0 exact strict service-XSD route remains unresolved. Both lanes documentation only; V2.0 selected XSD authoritative for actual validation, not affected runtime scope of this notation finding. Preserve historical correction overlay and old snapshots. Full audit and handoff gates pending; only after terminal closure VDS-007.
