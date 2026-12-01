# Phase C — DMS V2.1 independent normative and unsupported-response review
Date 2026-12-01. Parent 992841e62bdcd089664434d93f0679de88b5620e; preparation handoff 46579351050 SUCCESS; Common render 46579351153 SUCCESS on parent. Prior independently verified inventory and preparation report remain evidence. No earlier normative classification copied.

## Exact Common original and response boundary
COMMON_V2.1 exact source SHA256 a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32, 1274051 bytes; artifact 15453833855 ZIP SHA256 40d8255ab2be5415ae646b7620274487d4aecc7f0169c26838f43eb4b767e825 matches GitHub digest, CRC clean. All seven PNGs independently checked for SHA256, size and dimensions (1324x1871), and visibly read:
- p9 2e992a92c00db449f70256bc5d4fd1e96d3c9449b86b30eef5ab4fed7e422299
- p11 08918f0460860afb0de66e5f4ca57b0823b3de416da1d2164a198e188d1ec97f
- p17 3cd593a94277ac98de653b9578eaf3fcdb6b57399fcacd3135fdccefb0948939
- p30 30513db50a9880f987853ecdbab4d0fcafffda07ec9df09f804f021c6c94a036
- p32 94e116911442f86f2799db72b3704e7a66c589f4339cf57d1024c68c908c127e
- p36 56b9ba4f2dc58a66a5e31be52d4026d7e46827fef538d1fdb8b72ac359f205a6
- p41 524527bf1d61f594470018beea165297f2818c59ed869d47a168e618936e65fd
Actual p9 §1.2 Table2 and p11 §1.13 Table13 required Value and optional ErrorCode; p17 §§2.9/2.10 Tables9/10 existing DRCOM10-002 missing choice marker and ACK details; p30 §2.55 Table55, p32 §2.61 Table61 explicit Active/error choice; p36 §3.11 Table75 exact eight values; p41 §4.3.1 explicitly adds OperationNotSupported. Exact selected Enum V2.1 blob 311464690ad60749ed8d326217787e4b8ed0b718 matches all eight. Earlier V1.0/V2.0 exact Enum excludes it; no back-propagation. Base pp56–57 §4.3.2 differentiates wrong-address HTTP404, malformed XML freely selectable text and data quality; §4.4 pp57–58 describes exclusive response choice. No unique mandatory unsupported response representation established.
All 17 distinct immediate response types for 42 documented operations have a required two-branch choice with OperationErrorMessage of IBIS-IP.string. Required Value and optional direct ErrorCode form an executable selected-type path. If an actual immediate response is XSD-valid and correctly correlated with the exact provider/profile/operation, direct OperationErrorMessage/ErrorCode=OperationNotSupported is an explicit provider report of unsupported; not independent proof of actual implementation or manufacturer fault. This is a conservative semantic interpretation, not a mandatory wire representation or production matcher. Active/ErrorCode, DataAcceptedResponseData/ErrorCode, DataAcceptedResponseData/DataAccepted/ErrorCode and other nested data errors remain structurally valid but not automatically equivalent to that operation-error context. NoUpdatesAllowed, unknown UpdateID, failed update, negative ACK, arbitrary text, HTTP404 do not prove unsupported. Exact selected service UpdateAcceptEnumeration and UpdateStatusEnumeration independently checked; OperationNotSupported not in them. Existing DRCOM10-002 preserved; no XSD waivers. All per-operation unsupported_response remain null; profile review records exact structural context and limited interpretation, no auto-matcher.

## Original base and architecture
Exact archived raw base PDF reverified (2671005 bytes, 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a); original archive 9892036202 and prior source-pin evidence in inventory/preparation reports. Fresh local render scale 1.6, actual printed/physical numbers agree. New visibly inspected pages: 15,41,42,52,54,55,56,69,71,72,73,78,79,80,81,97–107; reread p53,94–96,110–111 (prior p57,107–111 evidence retained). Specific additional page fingerprints:
- p15 d29ccb48b9297714ace3962746a6fc1cfb66277e0cae04418f666e2972e06d9e
- p41 6d110e405938fc29d1a2930d70710cc9b5913dcf8a8e29b3f8434600f865b201
- p42 dabf828fbdbb9d5a0802c67b9a0a99a3dc8a794a001799e545bac0dfd39a3869
- p52 c0eecc9fac2edfa49679deb8a171f95a831499917d2506b888ac4b4cca0bf915
- p54 483bd6bcc392b99779d699ae0451bff883d5745332cfb85ab2e731e53a89124d
- p55 c83c1651b4c742999505f4c69db3ecdd531916e93b61135eee3ab21b449532c4
- p56 dc0d9581b31699f893d57b2131ee83f3690cef6ee27dab7206ac2c4a99e35924
- p69 ae4692524d70e49a28c833950bd637712ad361c0c892e3a4635e465a725eb847
- p71 016f9e18289938fa4eb864dc0426e63fea417e2b68616277da472e1625764094
- p72 c0ad391a9969366cd29e3d5dea44cca2fb8bc444103623bd7c2b07c027edc120
- p73 98bd9663a5c837bba2ba5ab68eb6c4148412b70d155990cefb7cd30fd0cdcf19
- p78 d971c07e95bed68ad1e79a53b129a9bed1683fb5075928b3868c8e2da2964864
- p79 39f54a60cbc8abb4bb761a4c047ed13db576950968612c45b73da38b1b945501
- p80 5d052bc8db9483c7b5a35e65f622d629af473ef6f5136c196f806ee2ff396f13
- p81 19af1ef9db4114a88400f206404bfad0359dcb752708dd2089df12738f92f32f
- p97 4856f13d83bd2a8cd19a8976b5cc79121983342665f24886085509ed8fc2e546
- p98 9ece22fc64c96f4bdf174f69971a29cd300a46bc6ec8595d7200004c875f8b12
- p99 087ed40636cf9e99efe84abcb386b5d0288f9ecf3d9e85f3a4d807a00942e6ca
- p100 bf55a604d13c33ecc5a7d397391eff977c5cbf598084fa7a8115181eb6c8e6ea
- p101 913b17e252720e65d17c916c3c1db3991670076907bf68c73f40cc3b3f0879e7
- p102 89c5675405e3b745cd6b5282d5eb122e9d439a90931a6a996b9937aea298525f
- p103 2531dd4c72bf39cda8f92ba64db239fd5797f91b58f71b988ec4dc5b94125e18
- p104 fff7b140d0ea77b5ddeb1a999d7850b1ec60d3058d16f54737079390eedf6c7f
- p105 a0c16885ae82c5e0bd555d7068c4236a9ca553dfd5428e6f17270ccb39a6dccb
- p106 80f475ceb6e67b3d9d1b5cdc114261ff5592753cacb2f1fce5eadbe5afbf9a41
Other pages not credited as visually read. Reproducible from raw original; no PDFs/PNGs committed. Architecture DE archive 9881897572 ZIP b1805ba4137d541867a9bb20fcd6ff0654331acc0356d8e1b838c9cec83d4510, CRC clean, raw exact 5418f24190468a1823699688cf86f98d812591ad2c7c2eada07b1d34889c20c2 1052021 bytes; p17 daa61bf2f90955bb6c41123b867d6fe05ef3a315cb501e1f963336e2f495a428, p18 cc5364ae1d092b28ab7c21359388f447fd91c5225eed53a57e0a7f6b4e502e4a. EN archive 11604343550 ZIP 7bede500cbc9010fc16f4ca86a09562bec2764e10056909e45e280a03016f436 CRC clean, metadata matches accepted 508cb52a9d9d459461954d46618d7b62a0ab9dc5698ef24e97fca2c458c551e4, p17 8e46e330f48da67ba82039e33ada6a541d055cc960e3a91975612af250d049e4 and p18 239190b6c372648d3d0c295f275abee607a98dfa3aa00284ffcb3f9d02c94dfb; original EN raw PDF not freshly available. Both sets visibly reread. §5.1.1 managed further services start/stop, §5.1.4 manual diagnostic start/stop, §5.1.3 alternative recovery methods. Base p69 static-assignment best practice allows omitting SMS/SDS; does not negate DMS presence or automatically prove every endpoint mandatory.

## Independent obligations and limits
Five derived core mandatory, 35 conditional, two unresolved. 25 peer-triplet operations conditional only on explicitly confirmed same provider/exact-profile peer for same data, not on schema or subdevice existence. Four conditional control/configuration operations SetDeviceConfiguration, StartService, StopService, ActivateDevice; RestartDevice fifth conditional specifically accepted update job plus DeviceRestartRequired; five conditional update operations. Update capability condition for InstallUpdate and GetUpdateHistory is conservative: p107 states HTTP file transfer minimum for any device, p110 distinguishes devices allowing updates; no blanket exemption from HTTP minimum, no unconditional successful install or support extrapolated. RetrieveUpdateState and FinalizeUpdate tied to same accepted job (support versus invocation timing distinct). FinalizeAllPendingUpdates tied to same-provider/profile InstallUpdate response NoUpdatesAllowed. GetUpdateHistory has no documented history subscription peers, no invention. DeactivateDevice and RestartService remain unresolved. All conditions false/unknown cannot fault; zero automatic probes; bodyless GET derived transport is not safety. 
- GetDeviceInformation: MANDATORY
- SubscribeDeviceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceInformation","equals":true}]}
- UnsubscribeDeviceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceInformation","equals":true}]}
- GetDeviceConfiguration: MANDATORY
- SetDeviceConfiguration: CONDITIONAL {"fact":"device_id_automatic_assignment_unavailable","equals":true}
- SubscribeDeviceConfiguration: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceConfiguration","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceConfiguration","equals":true}]}
- UnsubscribeDeviceConfiguration: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceConfiguration","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceConfiguration","equals":true}]}
- GetDeviceStatus: MANDATORY
- SubscribeDeviceStatus: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceStatus","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceStatus","equals":true}]}
- UnsubscribeDeviceStatus: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceStatus","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceStatus","equals":true}]}
- GetDeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceErrorMessages","equals":true}]}
- SubscribeDeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceErrorMessages","equals":true}]}
- UnsubscribeDeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceErrorMessages","equals":true}]}
- RestartDevice: CONDITIONAL {"all":[{"fact":"same_provider.same_profile.same_update_job.accepted","equals":true},{"fact":"same_provider.same_profile.same_update_job.status_DeviceRestartRequired","equals":true}]}
- DeactivateDevice: UNRESOLVED
- ActivateDevice: CONDITIONAL {"fact":"same_provider.same_profile.confirmed_support.DeactivateDevice","equals":true}
- GetServiceInformation: MANDATORY
- SubscribeServiceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetServiceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeServiceInformation","equals":true}]}
- UnsubscribeServiceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetServiceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeServiceInformation","equals":true}]}
- GetServiceStatus: MANDATORY
- SubscribeServiceStatus: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetServiceStatus","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeServiceStatus","equals":true}]}
- UnsubscribeServiceStatus: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetServiceStatus","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeServiceStatus","equals":true}]}
- StartService: CONDITIONAL {"all":[{"fact":"configured_further_service_assigned_to_this_device","equals":true},{"fact":"system_management_startup_context_confirmed","equals":true}]}
- StopService: CONDITIONAL {"all":[{"fact":"configured_further_service_assigned_to_this_device","equals":true},{"fact":"target_service_managed_by_this_device","equals":true}]}
- RestartService: UNRESOLVED
- GetAllSubdeviceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.SubscribeAllSubdeviceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeAllSubdeviceInformation","equals":true}]}
- SubscribeAllSubdeviceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetAllSubdeviceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeAllSubdeviceInformation","equals":true}]}
- UnsubscribeAllSubdeviceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetAllSubdeviceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeAllSubdeviceInformation","equals":true}]}
- GetDeviceStatusInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceStatusInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceStatusInformation","equals":true}]}
- SubscribeDeviceStatusInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceStatusInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceStatusInformation","equals":true}]}
- UnsubscribeDeviceStatusInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceStatusInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceStatusInformation","equals":true}]}
- GetAllSubdeviceStatusInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.SubscribeAllSubdeviceStatusInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeAllSubdeviceStatusInformation","equals":true}]}
- SubscribeAllSubdeviceStatusInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetAllSubdeviceStatusInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeAllSubdeviceStatusInformation","equals":true}]}
- UnsubscribeAllSubdeviceStatusInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetAllSubdeviceStatusInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeAllSubdeviceStatusInformation","equals":true}]}
- GetAllSubdeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.SubscribeAllSubdeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeAllSubdeviceErrorMessages","equals":true}]}
- SubscribeAllSubdeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetAllSubdeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeAllSubdeviceErrorMessages","equals":true}]}
- UnsubscribeAllSubdeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetAllSubdeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeAllSubdeviceErrorMessages","equals":true}]}
- InstallUpdate: CONDITIONAL {"fact":"same_provider.same_profile.update_capability_confirmed","equals":true}
- RetrieveUpdateState: CONDITIONAL {"fact":"same_provider.same_profile.same_update_job.accepted","equals":true}
- GetUpdateHistory: CONDITIONAL {"fact":"same_provider.same_profile.update_capability_confirmed","equals":true}
- FinalizeUpdate: CONDITIONAL {"fact":"same_provider.same_profile.same_update_job.accepted","equals":true}
- FinalizeAllPendingUpdates: CONDITIONAL {"fact":"same_provider.same_profile.InstallUpdate.response_NoUpdatesAllowed","equals":true}

## Historical findings and cardinality
Exact semantic registry blob df95d37a3cd9e4849b08f136bac3fd328ef4566c reviewed for relevant identities. V2.1 p104 Table31 incorrect non-Get data branch remains DMS-005, exact XSD correct Get-prefixed branch, no alias. p106 Table37 wrong Table27 cross-reference remains DRDMS22-001, actual target p105 Table33. p107 Table41 GetUpdateStates reference remains DMS-007, no operation invented. p110 Table50 InstallationSuccessfull prose remains DRDMS22-003, selected valid enum InstallationSuccessful. DMS-003 historical device ErrorMessage 10:* retained; p106 Table40 and selected SubdeviceErrorMessagesStructure likewise 10:*; do not lower or invent empty success data. Three subdevice lists have mandatory wrapper and 1:* inner items in exact XSD and visible Tables29/36/39. Their nonempty data constraints govern valid data responses, not provider-wide operation support or a requirement to own subdevices. No new finding identity or scope change; note subdevice cardinality context for separate historical coverage review if needed. Selected XSD is sole executable XML conformity authority. 
All 42 V2.1 reviewed, 40 terminal, 2 unresolved; previous rows unchanged. Total 92 rows reviewed, 84 terminal, 8 unresolved, 3/6 inventories. 12 new negative controls, 56 total; tri-state conditions both prior and V2.1. Full gates pending. No new XML instance tests, XSD modifications, live probes, global-root synthesis, production matcher or manufacturer verdict.

## Final visible-heading precision
First substantive schema run 46581670043 and handoff 46581670020 SUCCESS on c783f8104c8a08ded1bfb83f5c49802564c2ad41. Result archive 15454427910 SHA256 43acdcc6b8dfe7164cec2ed16577ce321626c977f7b56308adbc5861a01574d5, CRC clean; 26/26 status files and CSV rows exit 0; 3078 pilot OK lines including 56 rejected negative controls. Reopened actual base p57–58 to verify exact German §4.4 heading 'Konventionen für die Datenstrukturierung' and English heading 'Conventions for Data Structuring'. Fresh p58 original PNG SHA256 918ca50c276ed4e0688d61e571936bd2a0920c5ad8cce0b8af5020dd4da959d1 (scale 1.6, actual printed p58). Both describe exclusive response choice, no required OperationNotSupported representation. Corrected exact section string in matrix and validator, no semantic or count change. Full gates repeated on corrected pending HEAD.
