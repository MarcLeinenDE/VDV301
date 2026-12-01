# Phase C — DMS V2.1 independent official inventory
Date 2026-12-01. Parent terminal b52f16b28a3b77f41dc570b7471d303831e7c966, final schema 46510978893 and handoff 46510978904 SUCCESS; ai-mem PR #548 merged and F-20261130-309/310 verified. Existing authority and Phase-B finding counts unchanged.

## Exact release and original source
Official upstream VDVde/VDV301 tag VDV-301-2.1 resolves directly to commit 585e0bea34b64887db4276f1c94d5f3e78f06c66. Independently fetched all three files from both tag and work HEAD: exact contents and Git blob SHAs equal.
- IBIS-IP_DeviceManagementService_V2.1.xsd 191b43e01cdaba14b247725689a913c244a67eed
- IBIS-IP_common_V2.1.xsd 05977c9f86c7c9dd0b48f36a4a4e9be32e94659e
- IBIS-IP_Enumerations_V2.1.xsd 311464690ad60749ed8d326217787e4b8ed0b718
DMS includes Common V2.1 and Enumerations V2.1, Common includes Enumerations V2.1, no further enum includes. Exact selected official XSD remains executable XML conformance authority.
Original bilingual VDV 301-2 07/2018, VDV301-2_BASE_V2.1, source https://www.vdv.de/301-2-sds-v2-1-basicservices.pdfx, 2671005 bytes, SHA256 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a, 130 physical pages. Original raw PDF from archived source artifact 9892036202 (run 33752224704), ZIP SHA256 263b468f0d5752fa160e7d03e5097482c49e3e56650c8b33d014cc0cf5297030, CRC clean; extracted PDF exact accepted pin. Web screenshot returned cache miss; local PyMuPDF render from exact archived PDF at scale 1.6, printed/physical numbers agree. Actual visibly reviewed pp90–96, including body headings, row continuation and actual caption on p94.
- p90 PNG SHA256 e9388d666e25d6005dc6686941f02e2848ed789285e4c6e8c15736b547349f92
- p91 PNG SHA256 7294899b17521baaf66bc6883ec487e4ff8fe5e09fba1e4de3d47d718c907cd6
- p92 PNG SHA256 a0653627172a6370cdd0fa6bbb99b2bdac98ea633c898f64c18ca316f57456fc
- p93 PNG SHA256 a6e3263150cd32f5ae3b5c24dde9c0f3defb28566131f6be41e7e79e9e5b71fc
- p94 PNG SHA256 c0bfd3d1fcfb224a1334d27e5c957d305374279ed6488953d8a1ee461e3a588c
- p95 PNG SHA256 4997866b5afed30befda94a21d355666541243771c081bc50debd23c2063fa13
- p96 PNG SHA256 d1aa93c7b203a34aa3725ed9cfead55fbf51d77415ed718d1bc70caeda9652da
Reproducible from pinned PDF; no raw PDF/PNG committed.

## Independent inventory and XSD context
p90 §7.1 states DMS service presence on participating devices; separate from individual operation support. §7.1.1 Operations of DeviceManagementService starts p90, actual Table 11 spans pp91–94, caption p94 (printed "Tabelle 11", bilingual description retains editorial German "Operationen"). Independently transcribed 42 rows with page spans, request and response types; join line-wrapped operation names only, retain exact spelling.
- GetDeviceInformation — p91, no request payload → DeviceManagementService.GetDeviceInformationResponseStructure
- SubscribeDeviceInformation — p91, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeDeviceInformation — p91, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- GetDeviceConfiguration — p91, no request payload → DeviceManagementService.GetDeviceConfigurationResponseStructure
- SetDeviceConfiguration — p91, DeviceManagementService.SetDeviceConfigurationRequestStructure → DataAcceptedResponseStructure
- SubscribeDeviceConfiguration — p91, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeDeviceConfiguration — p91, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- GetDeviceStatus — p91, no request payload → DeviceManagementService.GetDeviceStatusResponseStructure
- SubscribeDeviceStatus — p91, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeDeviceStatus — p91–92, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- GetDeviceErrorMessages — p92, no request payload → DeviceManagementService.GetDeviceErrorMessagesResponseStructure
- SubscribeDeviceErrorMessages — p92, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeDeviceErrorMessages — p92, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- RestartDevice — p92, no request payload → DataAcceptedResponseStructure
- DeactivateDevice — p92, no request payload → DataAcceptedResponseStructure
- ActivateDevice — p92, no request payload → DataAcceptedResponseStructure
- GetServiceInformation — p92, no request payload → DeviceManagementService.GetServiceInformationResponseStructure
- SubscribeServiceInformation — p92, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeServiceInformation — p92, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- GetServiceStatus — p92, no request payload → DeviceManagementService.GetServiceStatusResponseStructure
- SubscribeServiceStatus — p92, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeServiceStatus — p92, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- StartService — p92–93, DeviceManagementService.StartServiceRequestStructure → DataAcceptedResponseStructure
- StopService — p93, DeviceManagementService.StopServiceRequestStructure → DataAcceptedResponseStructure
- RestartService — p93, DeviceManagementService.RestartServiceRequestStructure → DataAcceptedResponseStructure
- GetAllSubdeviceInformation — p93, no request payload → DeviceManagementService.GetAllSubdeviceInformationResponseStructure
- SubscribeAllSubdeviceInformation — p93, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeAllSubdeviceInformation — p93, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- GetDeviceStatusInformation — p93, no request payload → DeviceManagementService.GetDeviceStatusInformationResponseStructure
- SubscribeDeviceStatusInformation — p93, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeDeviceStatusInformation — p93, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- GetAllSubdeviceStatusInformation — p93, no request payload → DeviceManagementService.GetAllSubdeviceStatusInformationResponseStructure
- SubscribeAllSubdeviceStatusInformation — p93, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeAllSubdeviceStatusInformation — p93, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- GetAllSubdeviceErrorMessages — p93, no request payload → DeviceManagementService.GetAllSubdeviceErrorMessagesResponseStructure
- SubscribeAllSubdeviceErrorMessages — p93–94, SubscribeRequestStructure → SubscribeResponseStructure
- UnsubscribeAllSubdeviceErrorMessages — p94, UnsubscribeRequestStructure → UnsubscribeResponseStructure
- InstallUpdate — p94, DeviceManagementService.InstallUpdateRequestStructure → DeviceManagementService.InstallUpdateResponseStructure
- RetrieveUpdateState — p94, DeviceManagementService.RetrieveUpdateStateRequestStructure → DeviceManagementService.RetrieveUpdateStateResponseStructure
- GetUpdateHistory — p94, no request payload → DeviceManagementService.GetUpdateHistoryResponseStructure
- FinalizeUpdate — p94, DeviceManagementService.FinalizeUpdateRequestStructure → DeviceManagementService.FinalizeUpdateResponseStructure
- FinalizeAllPendingUpdates — p94, no request payload → DataAcceptedResponseStructure
84 exact XSD group members cover 42 pairs with exact documented type identities; 15 untyped group request members (11 Get, three device controls, FinalizeAllPendingUpdates) do not establish an XML payload structure. 19 actual global elements, distinct from group-local members. InstallUpdate/RetrieveUpdateState/GetUpdateHistory/FinalizeUpdate have group pairs and named types but no service-local global elements; FinalizeAllPendingUpdates has only the Response global. No synthetic aliases/roots. Compared to V2.0's 25 inventory rows, 17 additional rows: four triplets for AllSubdeviceInformation, DeviceStatusInformation, AllSubdeviceStatusInformation, AllSubdeviceErrorMessages, plus five update operations. Group order differs from printed table; preserve each authority's meaning.

## Initial normative navigation (not yet a classification)
- pp94–96 §7.1.2 and p96 §7.1.2.1 visibly describe firmware/configuration update lifecycle: controller installs, retrieves state, finalizes accepted job; persistent update history. The exact RestartDevice endpoint is explicitly named when DeviceRestartRequired is returned. This is a new V2.1 source context, not a basis for retroactive V1.0/V2.0 mandatory classifications. Determine applicability and operation-specific support independently; no update invocation.
- Exact V2.1 Enum has OperationNotSupported appended to the seven previously reviewed historical values. Presence is static executable value validity only; no uniquely established per-operation response representation, no assumption all ACK/HTTP errors indicate unsupported. Need independent visible Common V2.1 and general conventions, exact update response schemas, and service detail review.
- All 42 V2.1 operations inventory_verified_obligation_pending, UNRESOLVED; no normative claims credited yet. All earlier rows unchanged. Query-shaped update retrieval/history kept passive; update mutations prohibited automatic. No probes or device interaction authorized. New validator verifies exact 42 inventory rows, 84 group type pairs, actual 19 global roots and selected XSD dependencies, historical enum, exact page spans and no premature support/unsupported classification. Ten new negative controls; 44 total. 3/6 inventories, 92 operations, 44 terminal, 48 unresolved (42 unreviewed + six previously reviewed unresolved), 50 normatively reviewed. No XSD modification, no new XML instance test, no production matcher or manufacturer verdict. Full gates pending.
