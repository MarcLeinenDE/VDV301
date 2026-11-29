# VDS-004 source locator and version boundary review

Status: gate_pending, 2026-11-29. Starting terminal HEAD 7257afde043b93afb8959acf275907de537e58cb; VDS-003 substantive and final schema/handoff gates 46247742712, 46247742815, 46247899877, 46247899829 independently checked SUCCESS; ai-mem #440 merged and entries F-20261129-005/006 read. Classification remains structure_mismatch, cross_artifact_mismatch, error_with_advisory, reviewed_not_implemented.

## Original body and version scope

Re-downloaded render ZIPs 15302904932 (run 46245925566) SHA256 3f4c2047ba61080156c51dfd37709dfdee082106179f05e5326020cce6b966df and 15304220277 (run 46246080216) SHA256 47c491708f991b98d06bf0c17355e5a1cb07a84850813ef2711f2cf2be002329. ZIP integrity and all six PNG hashes/sizes independently verified; source pin registry matches manifests (V1.0 9280cc239cf71bb158ab5941b522a2c4c822420e07ed44f4d4111d9689418480 / 1202943 bytes; V2.0 c287df20d8225af2afcd37dfdb487eb4922b89ce78c287da91745d12b410c8a2 / 903444 bytes). Four visible original pages read: V1.0 p41 PNG 492d0423abf67f191fa5222813bae206b33291b90010cba14372d40c0f8e426b, p42 6680b622db8b64512bfe0895d4bd8c8ae59954c0ac4e5d603801ecbfedf36732; V2.0 p14 e73e726254b6be3db2526928daf39b5072df67f13e636fcb5b3150f12ecffbee, p15 6afa77f84bbc71d92ad48502063dae65e6a7685db2cbe7e9014407b11fefad3c. Actual body locators:

| Response | V1.0 | V2.0 |
| --- | --- | --- |
| SetVideoViewResponse | p41 §3.6.2.2 Table 9 | p14 §2.6.2.2 Table 5 |
| SetNextViewIndexResponse | p41 §3.6.3.2 Table 10 | p14 §2.6.3.2 Table 6 |
| GetDisplayStateResponse | p42 §3.6.4.2 Table 11 | p15 §2.6.4.2 Table 7 |
| VideoDisplayStateEnumeration | p42 Table 12 | p15 Table 8 |

Both versions show State a/-1:1 (six enum tokens On, Off, InvalidViewID, InvalidOperation, NetworkError, NoSync), CurrentViewID ordinary 1:1 IBIS-IP.int in SetVideoView/GetDisplayState, OperationErrorMessage ordinary 0:1 IBIS-IP.string in all three. No b alternative visible; leading minus is not a negative minimum per existing correction. Strongest disproof hypothesis: all rows intentionally alternatives; rejected as documentation reading because ordinary rows lack choice markers and alternative labels, especially the ordinary required CurrentViewID. Ambiguous solitary a notation separately VDS-006; no invented PDF grammar or attribution. V1.0 historical documentation only (VDS-001 unresolved exact XSD); V2.0 sole executable affected version; no earlier/intermediate/later publication in catalog verified in VDS-001 today. Common English technical tables, not separate German tables.

## Exact executable authority

All three blobs independently fetched on working HEAD and official VDV-301-2.0 tag, match service fcfdadd3b62a584370cae326004050b4dc832e23, Common 8608e3dcd665c197c34da7f6ec6af5a3758da164, Enumerations 27e3c183b00381d959622d13c10543123af8eef6. Service includes Common and Enums; Common includes Enums. Global roots L58,67,75; types L59–65,68–73,76–82. Single choice, optional OperationErrorMessage branch means empty XML response element can validate (not an HTTP empty body); at most one direct member accepted. State enum L8–17 matches all six PDF values. Common int L812–817 and string L842–847 require Value then optional ErrorCode; Enums L103–113 exact error values.

## Executable evidence and narrow diagnostic

Historical EV-103 controls retained. New test-only oracle tests all six State values per response, valid empty and single alternatives, empty string Value, ordered pairs and triples, int lexical/range limits, valid and hidden invalid optional ErrorCode, missing Value, malformed XML, wrong root, unknown/repeated/reversed members and mixed text. Conservative existing advisory lanes: State+CurrentViewID (optional third OperationErrorMessage) for SetVideoView/GetDisplayState; State+OperationErrorMessage for SetNextViewIndex. Requires exact closure/root, normative XSD FAIL, individually valid supplied members and sole decisive second-member content rejection. ID+message and State+message without ID for the two ID-bearing roots are invalid controls outside conservative advisory; no claim that they exhaust PDF grammar. Valid empty responses never trigger invalid advisory; no XSD repair, no production matcher, no device/HTTP behaviour claim. Test execution pending full gate.
