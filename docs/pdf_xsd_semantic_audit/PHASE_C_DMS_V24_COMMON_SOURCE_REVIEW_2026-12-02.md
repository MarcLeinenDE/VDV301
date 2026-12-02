# Phase C — DMS V2.4 Common original source review

Date 2026-12-02. Intermediate evidence, not obligation closure. Parent 02763a639046d5188ef6c3d01eff46ee4c7f5df7. Common pinned render run 46860885917, job 143389557392 and handoff 46860887520 SUCCESS on parent. ai-mem PR #608 verified merged 295f30d13ef57913b3b1fb11329ea53e2a4dc10d. No new normative operation classification.

## Source and archive verification
Official COMMON_V2.4, VDV 301-2-1 01/2023, https://www.vdv.de/301-2-1-sde-v2-4-commonstructure-enums.pdfx. Registered SHA256 01c233239d6d488dd814e3c9fc2a21841913298ef25442a21ab9208c4120452a, 1689647 bytes, pin evidence run 33658306978. Renderer manifest and successful job log match pin, 63 pages, 160 dpi PyMuPDF. CI navigation step independently refetched source and checked SHA256. Local independently downloaded artifact 15593785631, 2347370 bytes, SHA256 00cb5d4a2f0a7e3ff3446745ac136723ecbc051ebf8591317c59dd88d3206144 equals GitHub digest; CRC clean. All 14 PNGs matched manifest SHA256, byte size and 1323x1871 dimensions; PIL decode verification PASS. All 14 original printed pages visually inspected in two-page composites. Live screenshot of p38 additionally agrees; p20 live renderer failed. Raw PDF not in ZIP: local independent raw-byte rehash NOT performed. CI pin validation and independent PNG/ZIP verification are distinct.

| Printed page | PNG SHA256 |
| --- | --- |
| 3 | 00b335856b7dba9b3f63ab5ca33cfa0b8854a6cd9e5f160add878f22738427d5 |
| 6 | ddf3fd32941939800fa2e4def9fc107f9ff08a1802cc08493adbd471c66b8039 |
| 11 | 3f22b4359422e6517cfa9661d54e3456c9ca5ec5eda7766207b2b664ef1724c0 |
| 12 | a4d069b52152c4ae34f2200310d7b96caf4c7e47fe21f2e6616928bb8a39c823 |
| 13 | 34e31f46d3f2bb414cea4f6a17b99a7ffc10df95302832475babfa74650678e9 |
| 14 | 0a2b3f8c7d5605271fad5dbf956403457ee49b0d95cfb3daec6a06177d1f3b60 |
| 20 | 0dbb4885c4d42380090d789399a02028641c9853539b19f3c036af64ba24cbf2 |
| 35 | 025425702d50debee1271a22f5983d46dd76ee6e786db4fd080071a759ca6b75 |
| 36 | bb053a15b0a704b1ae1365ba741294b8a8acc209e34657d8713320d414002706 |
| 38 | 1b623050c4501a8dbe071784cfb58597feac2158c1bf45c43c63b94d3b9d16d2 |
| 42 | 5093681b4e0486fe7754c19b2e05389b695f8213dcf6b07d714e3499f3e8cb94 |
| 52 | 6675e7e394131935f1f1f999c54ecd523daddbf552a0d9898076cd49aebcd700 |
| 54 | 5079e5725486d17aac48f446185ce5601e7bd7b57101770ce54592f756639960 |
| 55 | 3479e9425bc522ea3a58cb0d95f1a1ad5ce8e140e205667d5bda6cc8c837b03e |

## Original body and exact candidate comparison
Refetched selected IBIS-IP_common_V2.4.xsd blob 1946fd37e29ced605654f49ea3d98cd2fbbdc8e4 and IBIS-IP_Enumerations_V2.4.xsd blob 2afed8cf23afa91db92b0f043cc5b4ad428b0f25. Candidate authority retained, no official XSD release claim. Static comparison only; no new instance tests.
- p3 title V2.4, p6 bilingual foreword identifies shared structures. pp11–14 §1 tables 1–17 relevant primitive wrappers: Value required, ErrorCode optional (e.g. p13 §1.13 Table 13 IBIS-IP.string); neither an omitted wrapper nor a bare ErrorCode is interchangeable with a populated wrapper.
- p20 §2.9 Table 9 DataAcceptedResponse: PDF two ungrouped 1:1 members. Exact XSD DataAcceptedResponseStructure mandatory exclusive xs:choice. Existing DRCOM10-002 explicitly includes V2.4 candidate scope. No duplicate identity, no aliases. p20 §2.10 Table 10 DataAcceptedResponseData: TimeStamp and DataAccepted required, ErrorCode and ErrorInformation optional, matching selected XSD.
- p35 §2.54 Table 54 SubscribeRequest: Client-IP-Address required, ReplyPort and ReplyPath optional, exact candidate sequence matches. p35 §2.55 Table 55 (caption p36) SubscribeResponse: Active, Heartbeat, OperationErrorMessage all optional, matches candidate sequence. PDF explanatory text recommends Active if no error message; XSD annotation recommends at least one member for meaningful data. Structural optionality is not proof of meaningful acknowledgement, subscription activation or heartbeat support.
- p38 §2.60 Table 60 UnsubscribeRequest same cardinalities as SubscribeRequest; matches. §2.61 Table 61 UnsubscribeResponse both members 0:1 in PDF; candidate Active required, OperationErrorMessage optional. Existing CE-024 and EV-124, no new finding. Continue to validate selected XSD; never waive missing Active from PDF alone.
- p42 §3.11 Table 75 ErrorCodeEnumeration eight values, including OperationNotSupported; exact enumeration matches. p52 §4.3.1 records introduction of OperationNotSupported in V2.1, not a normative permission to omit any operation. pp54–55 history reviewed, V2.3/V2.4 entries do not provide universal response or operation obligation rule. Keep contextual operation response mapping and provider support assessment separate.
- Checked existing semantic register identities CE-024 and DRCOM10-002 before interpreting observations. No changes to historical findings, XSDs, runtime mapping, obligation manifest or counters. No automatic probes, no new XML tests.

## Continuation and remaining sources
Old GC V2.4 raw artifact 9892036202 returned HTTP 404 on fresh connector download. Direct official PDF download failed; live screenshots of printed pages 47 and 55 failed. Prior preparation report retains verified GC raw hash and eleven visual pages; no retroactive loss of historical evidence. New request uses existing deterministic renderer with exact registered GC pin 048f805fe3ddc894556899a94e36ec1b5d93eea31b8cdc5a88fac5ad87235e4d / 1767094 bytes for remaining targeted printed pages 32,38,40,45–47,49,53–55,58,63. No workflow/tool modification or extra probe. Verify new render artifact and all requested pages; then complete SMS/architecture applicability and DMS V2.4 directional update lifecycle/34 row evaluation. Do not copy V2.2 obligations. Missing ID/timestamp/URI and later required metadata need explicit review without fabricated defaults. Counts unchanged: six inventories, 194 operations, 126 reviewed, 117 terminal, 77 unresolved, historical 192/192. Full normative gates and ai-mem milestone pending.
