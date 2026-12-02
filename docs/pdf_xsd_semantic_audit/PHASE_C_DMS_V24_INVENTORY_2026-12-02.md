# Phase C — DMS V2.4 independent published inventory and candidate authority
Date 2026-12-02. Parent 933e8379aff4e95fe45726deae4046d6c1e03a50; provenance correction gates 46670458317/46670458489 SUCCESS, ZIP 15499289039 SHA256 42bc07fb032b88a7fef5ed58308c72e13258d7c1fe32d1c3143f4a37d4e76e29 independently rechecked CRC clean, 26/26 status and CSV, 4967 OK, 91 negative controls. ai-mem PR #597 verified merged, 14803e95ceec94763c48ceb77b3473f497d3a6a1. No research imports.

## Exact source and visible original
DMS_V2.4 VDV 301-2-0 01/2023, official URL https://www.vdv.de/301-2-0-sde-v2.4-devicemanagementservice.pdfx, SHA256 347b9d5684b653d241370884a0163b0154c3028df23ad9cc61318275de1b17fd, 1298127 bytes, 35 pages; renderer verified raw pin, not independently rehashed raw PDF locally. Exact preparation HEAD bf6c5d63a8a73ef8a59f85b7116517ada96ab4b2 run 46667960932 SUCCESS, artifact 15497077129 SHA256 c82ffd5632dd0cb2107a5055099dcbbdf1ac6623cd6e99e98013ac3605d52207, independently downloaded digest/CRC clean, manifest all 19 PNG hashes, sizes and 1323x1871 dimensions verified. Visible original p13/14/15 reviewed individually, other requested pages viewed in four-page composites; no TOC-derived locators. 
- p3 17bb0c8ce7b2476587d8e41d90de2745a6d650c59899e07675099f19221e1b92
- p4 d448e9abbbcad803e0d5ccf3f4b8279bdbd9fa176fb0534c81ccce3a3d1515fa
- p9 c27417e229ab2b785fb87c82da3535b1f694cc4b2fde2b707219522f6871b8f5
- p10 abe275671e0fe949e323084ab731fc5d3b186a413ac37eb920a5f5f72cd1e04c
- p11 c1c5a85efdd2a3d282f8205bb153520becd3a545be7552ad3e55ba6dce37bacd
- p12 250edbdab79c4c6757bfe21da6915728fbf9ef6b1772013ac451ee63fa1c47b1
- p13 6147837e494d3f8adc70676a0352f43a44b8e7e0ff4b28b650028242b2e564da
- p14 3a3415df763be21c689781819b5b5a459367bf0939efcb3965c3a244b3d8c0f4
- p15 594621f21afa436407dfc9b84898057334fb1c566b8ae8dab007630185848a6e
- p16 f7b990046fc450d647e76ca58769cd7b6af730bd2c43dffbf7c87560db11fb28
- p19 1d987e367724bca4c0c4517b76a865c2344e2dbc0a1a66cec3bdc9371125fdd3
- p23 35a66b0ffa87a5713407f7c531e5fc2522d8cc29c457ffa94841ebd5da9b12fb
- p24 a5a561d6a8987049ea9636af6b158f03a7ccf087f30889d4731dc97f834f16fe
- p25 f404f84a809c387103c55c3965b8972fa8cdcc90825fc2c4ea5946eafb2d0154
- p26 bba6dcb79660c80549092eede0c188744f712ca363409a4307c2f7033df66e9c
- p27 ebfd3def444f86ba03103b749d694c495fd94c7cae6fd587528c1fc9c193a089
- p28 75d481b4dc8d300560950a1a3a77b4f3d23f01a6aab04531d8255e3cda22c95e
- p29 815a6dc2f176b33b9b2a7fe5a131e528311e207f3260ce04408db2d2238e1f37
- p30 586eef22e94bc4afdde616067281b48ea46c1b2b0d0ab9291bbde0bb215ea5bf

p3 identifies DMS V2.4; p4 foreword incorrectly mentions HtmlDisplayService, existing DRDMS24-001, not a DMS route. p9 and p10 §1 unnumbered subheadings, bilingual mandatory service presence (German: once per participating device and automatically starts; English: runs on each participating device). Not per-operation support. p11 §2 still mentions change configuration and central start/stop/restart; p13 §2 still mentions change configuration; stale prose does not restore deleted operations. Actual p13–15 Table 1, caption on p15, six footnote-1 markers "Operation is optional", 11/20/3 rows, no row crosses a page. No normative operation support reviewed at this stage.
- p13 GetDeviceInformation : — -> DeviceManagementService.GetDeviceInformationResponseStructure
- p13 SubscribeDeviceInformation : SubscribeRequestStructure -> SubscribeResponseStructure
- p13 UnsubscribeDeviceInformation : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p13 GetDeviceConfiguration : — -> DeviceManagementService.GetDeviceConfigurationResponseStructure
- p13 GetDeviceStatus : — -> DeviceManagementService.GetDeviceStatusResponseStructure
- p13 SubscribeDeviceStatus : SubscribeRequestStructure -> SubscribeResponseStructure
- p13 UnsubscribeDeviceStatus : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p13 GetDeviceErrorMessages : — -> DeviceManagementService.GetDeviceErrorMessagesResponseStructure
- p13 SubscribeDeviceErrorMessages : SubscribeRequestStructure -> SubscribeResponseStructure
- p13 UnsubscribeDeviceErrorMessages : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p13 RestartDevice [1] : — -> DataAcceptedResponseStructure
- p14 GetServiceInformation : — -> DeviceManagementService.GetServiceInformationResponseStructure
- p14 SubscribeServiceInformation : SubscribeRequestStructure -> SubscribeResponseStructure
- p14 UnsubscribeServiceInformation : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p14 GetServiceStatus : — -> DeviceManagementService.GetServiceStatusResponseStructure
- p14 SubscribeServiceStatus : SubscribeRequestStructure -> SubscribeResponseStructure
- p14 UnsubscribeServiceStatus : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p14 GetAllSubdeviceInformation : — -> DeviceManagementService.GetAllSubdeviceInformationResponseStructure
- p14 SubscribeAllSubdeviceInformation : SubscribeRequestStructure -> SubscribeResponseStructure
- p14 UnsubscribeAllSubdeviceInformation : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p14 GetDeviceStatusInformation : — -> DeviceManagementService.GetDeviceStatusInformationResponseStructure
- p14 SubscribeDeviceStatusInformation : SubscribeRequestStructure -> SubscribeResponseStructure
- p14 UnsubscribeDeviceStatusInformation : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p14 GetAllSubdeviceStatusInformation : — -> DeviceManagementService.GetAllSubdeviceStatusInformationResponseStructure
- p14 SubscribeAllSubdeviceStatusInformation : SubscribeRequestStructure -> SubscribeResponseStructure
- p14 UnsubscribeAllSubdeviceStatusInformation : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p14 GetAllSubdeviceErrorMessages : — -> DeviceManagementService.GetAllSubdeviceErrorMessagesResponseStructure
- p14 SubscribeAllSubdeviceErrorMessages : SubscribeRequestStructure -> SubscribeResponseStructure
- p14 UnsubscribeAllSubdeviceErrorMessages : UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- p14 InstallUpdate [1] : DeviceManagementService.InstallUpdateRequestStructure -> DeviceManagementService.InstallUpdateResponseStructure
- p14 RetrieveUpdateState [1] : DeviceManagementService.RetrieveUpdateStateRequestStructure -> DeviceManagementService.RetrieveUpdateStateResponseStructure
- p15 GetUpdateHistory [1] : — -> DeviceManagementService.GetUpdateHistoryResponseStructure
- p15 FinalizeUpdate [1] : DeviceManagementService.FinalizeUpdateRequestStructure -> DeviceManagementService.FinalizeUpdateResponseStructure
- p15 FinalizeAllPendingUpdates [1] : — -> DataAcceptedResponseStructure

## Exact candidate
PR #31 refetched open/unmerged, head f70bea978d3943862f3f51f9f9089d5196eeb2dc, source MarcLeinenDE/VDV301/candidate/dms-v2.4-xsd, base 14880bb33beec5c5dffe96315b730bd6c094a585. PR file lists exact matching selected blobs: IBIS-IP_DeviceManagementService_V2.4.xsd d222dfd98b2be3777576388da7ace8f333d24c3f; IBIS-IP_common_V2.4.xsd 1946fd37e29ced605654f49ea3d98cd2fbbdc8e4; IBIS-IP_Enumerations_V2.4.xsd 2afed8cf23afa91db92b0f043cc5b4ad428b0f25. Separate TVS change outside selected closure. Explicit candidate opt-in; no official promotion. 68 group elements, 12 global, 13 untyped request elements, 34 pairs. Exact declarations match V2.2/V2.3; no synthetic global roots. Independent full line comparison V2.2 vs V2.4: 464 lines each, exactly nine differing lines (6,7,189,249,252,255,407,408,450). Two include version changes and seven cardinalities; not the V2.3 fork as derivation authority. Earlier eight removed operations stay absent. p30 §2.1.3 no functional upgrade, §2.1.4 corrections; no separate V2.3 listed.
- p19 §2.9.2 Table9 device ErrorMessage 0:*; p24–25 §2.28.2 Table26 (caption on next page) subdevice ErrorMessage 0:*. Text recommends at least ten messages when available, not mandatory minimum. Existing DMS-003.
- p23 Table20 DeviceStatusImpact/Priority 0:1, Name/Flag 1:1, existing DMS-006. 
- p25 §2.31.1 Table27 all five InstallUpdate fields 0:1, existing DMS-004. p27 §2.32.1 Table30 RetrieveUpdateState UpdateID still 1:1; p27 Table32 UpdateStateData UpdateID/Timestamp required; p28 Table36 history UpdateID/Timestamp/URL required; p29 Table37 FinalizeUpdate UpdateID required. Candidate exact scoping checked; no broad optionalization.
- p11/p15 §2.1 optional URI and retrieval from preconfigured location if absent. p25 §2.31.1 requires suitable transfer protocol rather than V2.2 HTTP minimum; p26 Table29 URLTypeUnknown includes FTP example. p12/p16 §2.1.1 1–5 s polling, restart status, 10 s and 5 min defaults; p28 minimum history if updates supported and performed; p29 valid finalize invalidates UpdateID and controller shutdown/terminal-state trigger; NoUpdatesAllowed triggers FinalizeAllPendingUpdates. These are navigation and source observations for subsequent independent normative assessment, not terminal provider/consumer classifications. In particular missing ID/timestamp/URL and required later fields must be examined without inventing identifier generation or a default behavior. No new historical finding identity or new XML instance test.

## Inventory gate
All 34 new operations UNRESOLVED; 194 total, 126 normatively reviewed, 117 terminal, 77 unresolved (9 earlier reviewed, 34 V2.3 authority gap, 34 V2.4 pending). Five published inventories and one structural-only. Twelve negative controls added, 103 expected. Candidate-specific checker verifies exact closure and scoped change set, visible locators and markers. Historical 192/192 unchanged; zero probes; no XSD changes, no runtime matcher or manufacturer verdicts. Full gates pending.
