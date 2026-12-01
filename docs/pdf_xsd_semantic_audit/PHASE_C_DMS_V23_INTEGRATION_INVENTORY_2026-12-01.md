# Phase C — DMS V2.3 integration structural inventory and authority-gap review
Date 2026-12-01. Parent terminal 086a8cc9d39374e9121429b2b1675b3c6c3f7a3a; full schema 46661170551 and handoff 46661170294 SUCCESS, final result archive 15493649450 independently verified SHA256 32ef389b5e4386e4174822cbcf7a2f747afdda840dcdf47fa5927fa39701285b, 26/26, 4699 OK, 78 negative controls. Reviewed ai-mem PR #587 merged 1798da1b7095b451a8e03e94e45f6098ee96472f (F-20261201-317/-318). No inherited classification.

## Exact provenance and authority boundary
Selected service file IBIS-IP_DeviceManagementService_V2.3.xsd blob 5fe444cf6d10462cc23fd159eb963abbec42248f; earliest identified commit on this working history c9c086ac07f7e9bdb271c54f7a274e3cf0d03749 (2026-08-26, Integrate public schema candidate files), exact file blob fetched at that commit and identical. This establishes integration history, not original upstream authorship. Current routing_overrides_v0.1.json integration_only_gates explicitly requires opt-in and denies official release status. Exact selected dependency closure: Common V2.3 0d8926c4063c12de9a5e68b6f0addaab35a55dc1, Enumerations V2.2 2a23b512379b18e8f122ac1272cef8229fb86283. Common V2.3 includes Enumerations V2.2; no substitution of candidate Common V2.4 or alternate Common V2.3 overlay.
Refetched official VDVde/VDV301 tag VDV-301-2.3 commit 39bf0c5bd7722eb1fae1069c8ad0bf37f487e9ef and root contents: DMS file V2.2 blob c589e9f9d9b9a0f60309a275ec36b76b8c5d1f1d, no DMS V2.3 file, official Common V2.3 and Enum V2.2 exact selected blobs. Refetched official publication catalog https://www.vdv.de/ip-kom-oev.aspx on 2026-12-01: standalone DMS V2.2 and V2.4 listed; no standalone V2.3 listed. General Conventions and Common V2.3 are listed; cannot establish independent DMS V2.3 operation-support obligations from their existence. No registered DMS V2.3 original source or body to cite. Not a universal claim of nonexistence of every possible external source. No official promotion. Open upstream PR #31 targets DMS V2.4, not proof of official V2.3. No external PR changes.

## Independent structural inventory
Transcribed exact V2.3 group and global declarations in XSD order, not V2.2 PDF order. 34 pairs, 68 unique local group members, 12 global elements, 13 untyped request members; 17 distinct response types. All group member names/types and global declarations equal V2.2 comparator; no new roots. Full text comparison shows three changed lines: Common include V2.2 -> V2.3; DeviceManagementService.GetDeviceErrorMessagesResponseDataStructure/ErrorMessage minOccurs 10 -> 0; SubdeviceErrorMessagesStructure/ErrorMessage minOccurs 10 -> 0 (both maxOccurs unbounded; V2.3 lines 189 and 450). Confirmed historical DMS-003 version boundary report (2026-10-09) includes V2.3 integration comparison and earlier EV-127 instance checks; not a new finding or new XML instance test. Candidate V2.4 later documented 0:* not retroactive. XSD validity follows selected exact schema. This static structural review does not assert transport endpoints, runtime support or safe invocation.
- GetDeviceInformation: (untyped request) -> DeviceManagementService.GetDeviceInformationResponseStructure
- SubscribeDeviceInformation: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeDeviceInformation: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- GetAllSubdeviceInformation: (untyped request) -> DeviceManagementService.GetAllSubdeviceInformationResponseStructure
- SubscribeAllSubdeviceInformation: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeAllSubdeviceInformation: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- GetDeviceConfiguration: (untyped request) -> DeviceManagementService.GetDeviceConfigurationResponseStructure
- GetDeviceStatus: (untyped request) -> DeviceManagementService.GetDeviceStatusResponseStructure
- SubscribeDeviceStatus: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeDeviceStatus: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- GetDeviceStatusInformation: (untyped request) -> DeviceManagementService.GetDeviceStatusInformationResponseStructure
- SubscribeDeviceStatusInformation: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeDeviceStatusInformation: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- GetAllSubdeviceStatusInformation: (untyped request) -> DeviceManagementService.GetAllSubdeviceStatusInformationResponseStructure
- SubscribeAllSubdeviceStatusInformation: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeAllSubdeviceStatusInformation: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- GetDeviceErrorMessages: (untyped request) -> DeviceManagementService.GetDeviceErrorMessagesResponseStructure
- SubscribeDeviceErrorMessages: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeDeviceErrorMessages: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- GetAllSubdeviceErrorMessages: (untyped request) -> DeviceManagementService.GetAllSubdeviceErrorMessagesResponseStructure
- SubscribeAllSubdeviceErrorMessages: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeAllSubdeviceErrorMessages: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- GetServiceInformation: (untyped request) -> DeviceManagementService.GetServiceInformationResponseStructure
- SubscribeServiceInformation: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeServiceInformation: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- GetServiceStatus: (untyped request) -> DeviceManagementService.GetServiceStatusResponseStructure
- SubscribeServiceStatus: SubscribeRequestStructure -> SubscribeResponseStructure
- UnsubscribeServiceStatus: UnsubscribeRequestStructure -> UnsubscribeResponseStructure
- RestartDevice: (untyped request) -> DataAcceptedResponseStructure
- InstallUpdate: DeviceManagementService.InstallUpdateRequestStructure -> DeviceManagementService.InstallUpdateResponseStructure
- RetrieveUpdateState: DeviceManagementService.RetrieveUpdateStateRequestStructure -> DeviceManagementService.RetrieveUpdateStateResponseStructure
- GetUpdateHistory: (untyped request) -> DeviceManagementService.GetUpdateHistoryResponseStructure
- FinalizeUpdate: DeviceManagementService.FinalizeUpdateRequestStructure -> DeviceManagementService.FinalizeUpdateResponseStructure
- FinalizeAllPendingUpdates: (untyped request) -> DataAcceptedResponseStructure

## Authority gap representation and fail-closed behavior
New inventory_state structural_inventory_verified and per-row documented_inventory unverified, inventory_locator null, documented types null, structural_types exact, interaction_role structural_request_response_pair, review_state authority_gap_reviewed_unresolved. No fabricated PDF locators, optional markers, normative role, support duty or transport assertion. All 34 UNRESOLVED and service_presence UNRESOLVED for this selected integration profile. Earlier four normative inventories unchanged; earlier 9 unresolved retained. General Conventions/Common V2.3 may constrain behavior where applicable, but there is no independently established support authority for this exact integration service. No copied V2.2/V2.4 mandatory/conditional/optional classifications; no unique unsupported response or automatic matcher. Probe policy conservative (passive query shape or prohibited automatic); zero probes authorized. 
Counts: 5/6 verified inventories, comprising 4 published-source inventories and 1 structural-only integration inventory; 160 recorded operations, 126 normatively reviewed, 117 terminal, 43 unresolved (9 earlier plus 34 authority-gap). Review of authority gap is not normative per-operation review credit. Historical 192/192 unchanged. Eleven new negative controls expected (89 total), exact selected closure, exact structural comparison, no false documentary source or unsupported classification. Full gates pending. No new XML instance tests, XSD modifications, manufacturer verdicts, device communication or synthetic global roots.
