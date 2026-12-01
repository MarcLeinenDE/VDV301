# Phase C — DMS V2.2 independent official inventory
Date 2026-12-01. Parent a1251a91fb75051151944be6371c5a3bb757b639; preparation handoff 46586985170 SUCCESS; pinned original render 46586985079 SUCCESS on parent. Prior terminal DMS V2.1 and memory PR #568/#570 remain verified.

## Original publication and exact authority
Official upstream VDV-301-2.2 tag commit f283697124750d12189b960b302b399769bad530, exact work/tag contents and blobs independently compared:
- IBIS-IP_DeviceManagementService_V2.2.xsd c589e9f9d9b9a0f60309a275ec36b76b8c5d1f1d
- IBIS-IP_common_V2.2.xsd 468fee6d177e7185dbcd5d3f90cfb114e29e01ae
- IBIS-IP_Enumerations_V2.2.xsd 2a23b512379b18e8f122ac1272cef8229fb86283
DMS includes Common and Enum V2.2; Common includes Enum V2.2; no further enum includes. Exact selected official XSD remains executable authority. Eight ErrorCodeEnumeration values including OperationNotSupported verified statically, not a normative response rule.
Original VDV 301-2-0 DMS V2.2 08/2019, DMS_V2.2, official URL https://www.vdv.de/301-2-0-sdes-v2-2-devicemanagementservice.pdfx, 1173719 bytes, accepted SHA256 72cef70072e5f586ba57e7886657b1808a87ec7a6c4f39a519263105eb83f97e, 36 pages. Pinned renderer run 46586985079, artifact 15457512113 ZIP SHA256 295f53d9b924f22ef7def1b318e20eff768f33267153130b0b88c0c5e919d0f3, CRC clean; source manifest matches pin/size and original page count. All nine PNGs independently verified for SHA256, size and dimensions 1324x1871 and visibly inspected; actual printed=physical pages:
- p4 PNG SHA256 8c01cfda694c0dc2a1d71557120a09b5ce8b181d295ec9174f7758ab21a69b85
- p10 PNG SHA256 2684c53034001c481ac03a844f491b5d83671b81e626fac1617fdfa721e7534a
- p11 PNG SHA256 ff205e28a0f20f029f9f143048ed6ab12e5a208457aa66cabfecb4fd579deb03
- p12 PNG SHA256 0cfd3119617820fb284ace0541f9827d30e32a158dd063b557533c47faf6026d
- p14 PNG SHA256 6fdf988a18c58934a978e1939f86c6d70237501d37e99fdb63e7448962b25d06
- p15 PNG SHA256 1f7ae1ef5f20ac89dc5b937ba0f36f91aa8cd3e11981bff4647981ca80b3fac4
- p16 PNG SHA256 24c4f47483f7fe52fb8c01c39954e0815f6cb78ee71726f02ec064c2f8694e01
- p18 PNG SHA256 947e51b4cfc795dcd9dcdd5ea92068075e6c9310fcfe8e653b8cad16a8b8aaa9
- p31 PNG SHA256 f8f12ba60473a69d82fc2877a0ef6c94cdd5470b35b54a7227e95ced4e57bad3
Web screenshot cache misses for inventory/history overcome by exact pinned renderer. Raw PDF not locally rehashed (renderer independently checks byte pin before producing evidence and navigation); no raw PDFs or PNGs committed. DE p10 §1.1 Aufgaben des Dienstes und die Nutzung and EN p11 §1.1 Tasks of the Service and its Usage explicitly establish mandatory service presence on participating devices. Separate from individual operation support.

## Original Table 1 independent rows
Actual §2 Operations of DeviceManagementService begins p14, Table 1 spans pp14–16, caption p16 (literal bilingual Tabelle/Table 1, German wording also in English caption). The actual superscript 1 and p16 footnote "Operation is optional" mark exactly six rows. The other 28 have no marker; do not infer universal mandatory support solely from absence of a marker. Join only line-wrapped operation/type names, keep marker separate.
- GetDeviceInformation — p14, no request payload → DeviceManagementService.GetDeviceInformationResponseStructure; unmarked
- SubscribeDeviceInformation — p14, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeDeviceInformation — p14, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- GetDeviceConfiguration — p14, no request payload → DeviceManagementService.GetDeviceConfigurationResponseStructure; unmarked
- GetDeviceStatus — p14, no request payload → DeviceManagementService.GetDeviceStatusResponseStructure; unmarked
- SubscribeDeviceStatus — p14, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeDeviceStatus — p14, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- GetDeviceErrorMessages — p14, no request payload → DeviceManagementService.GetDeviceErrorMessagesResponseStructure; unmarked
- SubscribeDeviceErrorMessages — p14, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeDeviceErrorMessages — p14, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- RestartDevice — p14, no request payload → DataAcceptedResponseStructure; explicit optional (footnote 1)
- GetServiceInformation — p14–15, no request payload → DeviceManagementService.GetServiceInformationResponseStructure; unmarked
- SubscribeServiceInformation — p15, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeServiceInformation — p15, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- GetServiceStatus — p15, no request payload → DeviceManagementService.GetServiceStatusResponseStructure; unmarked
- SubscribeServiceStatus — p15, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeServiceStatus — p15, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- GetAllSubdeviceInformation — p15, no request payload → DeviceManagementService.GetAllSubdeviceInformationResponseStructure; unmarked
- SubscribeAllSubdeviceInformation — p15, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeAllSubdeviceInformation — p15, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- GetDeviceStatusInformation — p15, no request payload → DeviceManagementService.GetDeviceStatusInformationResponseStructure; unmarked
- SubscribeDeviceStatusInformation — p15, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeDeviceStatusInformation — p15, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- GetAllSubdeviceStatusInformation — p15, no request payload → DeviceManagementService.GetAllSubdeviceStatusInformationResponseStructure; unmarked
- SubscribeAllSubdeviceStatusInformation — p15, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeAllSubdeviceStatusInformation — p15, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- GetAllSubdeviceErrorMessages — p15, no request payload → DeviceManagementService.GetAllSubdeviceErrorMessagesResponseStructure; unmarked
- SubscribeAllSubdeviceErrorMessages — p15, SubscribeRequestStructure → SubscribeResponseStructure; unmarked
- UnsubscribeAllSubdeviceErrorMessages — p15, UnsubscribeRequestStructure → UnsubscribeResponseStructure; unmarked
- InstallUpdate — p15, DeviceManagementService.InstallUpdateRequestStructure → DeviceManagementService.InstallUpdateResponseStructure; explicit optional (footnote 1)
- RetrieveUpdateState — p15, DeviceManagementService.RetrieveUpdateStateRequestStructure → DeviceManagementService.RetrieveUpdateStateResponseStructure; explicit optional (footnote 1)
- GetUpdateHistory — p15–16, no request payload → DeviceManagementService.GetUpdateHistoryResponseStructure; explicit optional (footnote 1)
- FinalizeUpdate — p16, DeviceManagementService.FinalizeUpdateRequestStructure → DeviceManagementService.FinalizeUpdateResponseStructure; explicit optional (footnote 1)
- FinalizeAllPendingUpdates — p16, no request payload → DataAcceptedResponseStructure; explicit optional (footnote 1)
All 34 pairs match 68 actual local XSD group declarations; 13 untyped request members are not payload structures. 12 actual globals, no synthesis. 17 distinct response types, not yet reviewed for unsupported response semantics. No normative classification copied; all 34 operations UNRESOLVED / inventory_verified_obligation_pending.

## Independent V2.1 → V2.2 version boundary
Actual printed p31 §2.1.1 Funktionale Erweiterungen / Functional Upgrade records removal of activation/deactivation operations of devices/services and marking of optional operations. Exact selected schemas: V2.1 84 group members / 19 global elements; V2.2 68 / 12. All retained member names/types equal, no added group/global declarations; no claim that full payload types are identical. Eight removed operations: SetDeviceConfiguration, SubscribeDeviceConfiguration, UnsubscribeDeviceConfiguration, ActivateDevice, DeactivateDevice, StartService, StopService, RestartService. Seven removed globals: DeviceManagementService.ActivateDeviceResponse, DeviceManagementService.DeactivateDeviceResponse, DeviceManagementService.RestartServiceRequest, DeviceManagementService.SetDeviceConfigurationRequest, DeviceManagementService.SetDeviceConfigurationResponse, DeviceManagementService.StartServiceRequest, DeviceManagementService.StopServiceRequest. Four removed named request types SetDeviceConfigurationRequestStructure, StartServiceRequestStructure, RestartServiceRequestStructure, StopServiceRequestStructure; extracted complete top-level type blocks (43 -> 39) show retained DeviceStatusStructure expanded by required DeviceStatusImpact and DeviceStatusPriority, existing DMS-006. No missing global root or older-operation synthesis. Removed operations are outside V2.2 inventory, not optional rows and not evidence of an individual provider defect.
Original p4 DE foreword and p12 German summary still describe configuration change and service start/stop/restart; p14 EN summary retains configuration change, not service start/stop/restart. p18 §2.5 GetDeviceConfiguration setter prose and Tables4/5 response data corroborate existing DR3012V20-007. Stale summary wording recorded as observation only; English foreword continuation p5 not newly reviewed. Separate historical finding identity/version-boundary review before any new finding claim. DMS-006 existing original p23 Table20 and XSD contradiction retained; not a new finding or waiver.
Original p16 §2.1 Update of Firmware and Configuration separately describes accepted update lifecycle, query/finalization and restart on DeviceRestartRequired. Preserve explicitly optional operation marking independently from conditional behavioral support, future provider/consumer obligation review, and safety. No invocation authorized.

4/6 inventories, 126 recorded, 92 normatively reviewed, 84 terminal, 42 unresolved (34 new pending and eight earlier reviewed unresolved). 13 new negative controls, 69 total. Historical Phase B 192/192 unchanged. No XSD modifications, new XML instance test, global-root synthesis, live probe, runtime matcher or manufacturer verdict. Full gates pending.
