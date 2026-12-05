# Phase C — DoorStateService V2.1: original general operation conventions and instance-scope boundary

2026-12-05. PHASE-C-DOOR-V21-TRANSFER-17. Exact parent 4c99dad443e8d1dcaf306e7192190fa2d50be2ff; pinned renderer 47528045443 SUCCESS, depth-2 handoff 47528045497 SUCCESS. Intermediate source-evidence checkpoint; no canonical inventory/duty/group/finding/XSD changes.

## Verified original archive

VDV301-2_BASE_V2.1, official VDV 301-2 07/2018, https://www.vdv.de/301-2-sds-v2-1-basicservices.pdfx, 130 physical pages. Fresh canonical pin SHA256 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a / 2671005 bytes / pin run 33752224704. Downloaded archive 15935921984, 4171671 bytes, independently computed SHA256 f10e673a1aec16db68ae3dc26106a8542639d494c049b06c7819f3122123db95 matches GitHub; CRC clean. Manifest exact source ID/hash/size matches fresh registry. Exact page set 5–8,41–59; all 23 PNGs independently verified size/hash, 1324x1871 dimensions and PIL decode; all 23 actually visually opened (individual pp41/42/59, paired page views for other pages). Printed/physical page numbers match. Navigation JSON used solely for orientation. Raw PDF not locally rehashed; runner verified pin. Individual PNG SHA256:
- p5 48a7689fc624e2ea2a8c63221b8eae803d7061a3973985fd9c62a1cd5e795cde
- p6 19529d82bb95bc571744d9155b158dfd94ce90cb44e74e3874d6f18f7d8c72fd
- p7 12b4c5aee89696576f75c5d5d98ea5773a7d80258012cce9c05ad256a9954855
- p8 c83b14dded4239a1d5ee818dd314de9bd7869120185c91724914ede693609fa8
- p41 ddac048cb8f17aeeed9bb39f966c36b092d086cfa28f2b5d6296cd22692eb7a8
- p42 ad1e622ef0184e04e6be9e9e2f7e50770f5e4a6f56173237468bea2531818e32
- p43 b48b151bf42dab028b8b1f740aa07e0f46dcfb0da7738a37e428a8b43ff2b44b
- p44 0df4c04e22f7119afcda8be6e069433011990022a75536eb8a71b2b8a415ab42
- p45 519fc57093915cbffaf8790d72e50fc4ef9e9af0186bb023310c5ba42f29d1ea
- p46 9e09c7eb8d3614a9ddd26ae3a339fc25e9a850859892f3ad1cdcd563945eac64
- p47 35444fc5927bd75e3ca293b5e8e7a6eb29d14a892ddebe66dc3b834aefe68f35
- p48 da1232151d7bf0e04be3ef8c9b7339a2a50aea51a4326d875262e6ba3d417aa6
- p49 abe11c51c7aecc07c3bbada73150c7a750203305b5d2db5a84ac0c7b3ad2400b
- p50 cfdbe5ed0516bf23bfcfca9fae0e1d2f553894353cc5106e3019cc28c62ebf44
- p51 01c0963979aaef3fd8e66afc002cef21d6cf811242ed7630da2187df7cd90959
- p52 f8af8affc958aac04cd7ab9a5a453e2d7d6d1e9f16d60f33f80a34760f304f40
- p53 04ae62965ef87ce9c6dbf0e70773e24dc8efbf1b512d8f95755571ce017f6bce
- p54 37915fc01c566fa4c77fe1c13ee31f5f1c380adcaa695afcdc0f30a8cb008f64
- p55 00c2f28f2e2d6f55dd2a1922944c5569a4b0d9027e6b8ee2dacf90bd1da7f7b0
- p56 5608ed784b37211e1dc39190eb6877247def036021d0c9e4a00d522d5866cda5
- p57 6de02f529a4f17a8372d856fbd969e0818de70cc7c7eda7a126d8749f5b5e12a
- p58 9db06f1203e410bfdfda136630f96f5405188870d3bf78a76c04b15c69e4d78a
- p59 dbff96634b2c621be91b7dea09afebbdf2e4c043c24ba87533158b9bf4c0d2c4

p5 foreword: separate functional service documents and technical foundations/base services, supports contemporaneous Base document context; not express version selection from Door bibliography. pp6–8 TOC used only for navigation. p41 Figure4 service data/request/response illustration, §4.1 HTTP service operations; §4.1.1 p41–42 both language tracks method based on provided data. §4.1.1.1 p42 POST with data, §4.1.1.2 pp42–43 GET without data, including all Get operations explicitly. p43–44 §4.1.2 naming convention, p44–46 §§4.1.2.1/4.1.2.1.1 data-oriented and Set; pp46–47 §4.1.2.1.2 Get current data; p47 §4.1.2.1.3 Subscribe automatic notification of data change, polling unchanged data to be avoided; p48 §4.1.2.1.4 Unsubscribe termination; pp48–49 §4.1.2.1.5 Retrieve parameter-specific information, generally no subscription. Generic no-parameter example/list not permission to omit required DoorID. pp49–52 List and control examples do not establish Door duties or operations. p53 §4.1.2.3 Validate unrelated; §4.1.3 both language tracks reproduce exact G=>S or U, S=>G and U, U=>G and S. pp53–54 §4.1.4 differentiates Get current data without parameter and Retrieve result dependent on dataset. Door-specific Retrieve description returns current state of selected door; do not turn generic wording into a payload conflict or add subscription peers. p54 §§4.1.5/4.2 control and UDP separate, no multicast Door transport inferred. pp55–56 §4.3.1 service state definitions are separate from discovery, implementation support and deployment expectation. pp56–57 §4.3.2 network/TCP/HTTP/UDP error mechanisms (example wrong address 404), faulty request XML free-text response, data quality error-code wrapper. §4.4 pp57–58 response choice data OR free error, naming of service-specific structure types; not global XML-root authority or mandatory unsupported wire representation. No newer HTTP-version rule, Heartbeat member or callback ACK imported from later conventions.

## Independently derived Door operation method / context inventory (pre-module evidence)

Fresh exact service file at parent blob abff0f3960e2ec7a9caaa9ddeb6efff8f4183805, 16 local elements in DoorStateServiceGroup, zero global declarations, selected Common V1.0 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c and Enum V1.0 a9bea5bc73003ed91ded8519db06c32c4067831d. No Door override in current routing_overrides_v0.1.json established in prior read. Do not equate group-local name with known globally valid wire root. All actual operation names service-prefix local elements; bodyless Get still untyped local request, xs:anyType, DRS-003. All immediate responses choice. Explicit role/transport table:
| Operation | Method | Request type | Immediate response type | Error branch |
| --- | --- | --- | --- | --- |
| GetDoorOpenStates | GET | none | DoorStateService.GetDoorOpenStatesResponseStructure | OperationErrorMessage |
| SubscribeDoorOpenStates | POST | SubscribeRequestStructure | SubscribeResponseStructure | OperationErrorMessage |
| UnsubscribeDoorOpenStates | POST | UnsubscribeRequestStructure | UnsubscribeResponseStructure | OperationErrorMessage |
| GetDoorOperationStates | GET | none | DoorStateService.GetDoorOperationStatesResponseStructure | OperationErrorMessage |
| SubscribeDoorOperationStates | POST | SubscribeRequestStructure | SubscribeResponseStructure | OperationErrorMessage |
| UnsubscribeDoorOperationStates | POST | UnsubscribeRequestStructure | UnsubscribeResponseStructure | OperationErrorMessage |
| RetrieveSpecificDoorOpenState | POST | DoorStateService.RetrieveSpecificDoorOpenStateRequestStructure | DoorStateService.RetrieveSpecificDoorOpenStateResponseStructure | ErrorMessage |
| RetrieveSpecificDoorOperationState | POST | DoorStateService.RetrieveSpecificDoorOperationStateRequestStructure | DoorStateService.RetrieveSpecificDoorOperationStateResponseStructure | ErrorMessage |
Transport derivation from Door p9–12 actual request declarations and Base §4.1.1 pp41–43 both languages. Error branch all IBIS-IP.string selected V1.0; ErrorCode optional and only seven allowed values. DRS-002 exact Retrieve ErrorMessage vs PDF OperationErrorMessage; no alias. No unique unsupported representation. Unknown DoorID is not unsupported operation. All unsupported_response null unless independently source-backed later. All operations passive_only, auto false until approved safe runtime work. Subscribe changes subscription state, Unsubscribe terminates subscription: no automatic invocation. General Subscribe clause proves automatic change notification, not exact callback XML root, callback ACK, cadence, or unconditional delivery in all service states. No service-specific callback mapping invented. Heartbeat member absent in selected response; actual event validity interval still to be checked.

## Scope and next bounded source review

Base p59 §5.1.1 German actual body says configuration specifies device/service/version and warns against duplicate same-service/same-version startup that contravenes IBIS-IP and may cause inconsistencies. Earlier Door p7–8 expressly allows one instance for all observed doors or separate instance per door. Do not promote the general warning to a blanket duplicate-Door failure. Strongest disproof of conflict: wording qualifies duplicates contrary to specification, and specific Door topology may be an explicit allowed exception. Need actual §5.1.1 English continuation and §5.1.2 body before attributing conflict or resolving scope. Provider evidence keyed by same provider instance, exact profile, service, family and role; not aggregate across same-name devices. No fixed number of doors or per-vehicle minimum inferred. Configuration/deployment expectation separate from normative support.

Two documented complete groups DoorOpenStates and DoorOperationStates. Base §4.1.3 exactly matches existing shared model; group direct clauses/conditional closure applicable only with independently confirmed same-instance scope/application, no fabricated support. Independent mandatory baseline not yet established by inspected purpose/table wording alone; no automatic MANDATORY/OPTIONAL assumption from XSD or unmarked Table1. Two RetrieveSpecific distinct, no invented subscription peers; determine separate provider duty; retain UNRESOLVED if insufficient source. No claim that all six peer duties become unconditional because group inventory exists. Final module validator must use actual module counts and generalize current hardcoded SubscribeDeviceStatus convention locator selection to exact service/family (no cross-service alias), preserve prior DMS/SMS bytes and regression checks.

One remaining targeted Base source request p19–26,32,38–40,60–61 based on actual TOC: notation/version, information validity period and communication protocol §2.3/2.4, specified services, HTTP publication, §5.1.1 continuation/§5.1.2. Do not require endless source reopening to invent a certainty not provided by specification: after these relevant pages, record unresolved scope explicitly where evidence is absent and construct canonical inventory/duty module and group extension with negative controls and full gates. Exact body locator authority, not navigation. No automatic probes/live invocation, XSD edits, manufacturer verdict, new findings or deferred simulator implementation. Prior 7/39 XML profiles, 200 operations, 166 reviewed, 156 individually classified, 44 unresolved, 42 canonical groups, historical 192 record IDs, zero automatic probes; unchanged until catalog gate. SDK-TOOL-001 provider-first, SDK-CLIENT-001 deferred.
