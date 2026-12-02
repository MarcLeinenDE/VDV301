# Phase C — DMS V2.4 independent normative obligation review

Date 2026-12-02. Parent cf747e3a04ada786726ebcfd35caecea37a798e2, handoff 46886131501 SUCCESS. Source evidence: PHASE_C_DMS_V24_OBLIGATION_PREPARATION_2026-12-02.md, PHASE_C_DMS_V24_COMMON_SOURCE_REVIEW_2026-12-02.md, PHASE_C_DMS_V24_GC_SOURCE_REVIEW_2026-12-02.md, PHASE_C_DMS_V24_LIFECYCLE_SOURCE_REVIEW_2026-12-02.md and inventory report. No new visual or XML instance tests in this commit. Exact DMS and Common candidate response definitions refetched. Candidate remains non-official; no inherited V2.2 obligation source.

## Classification
Three derived core operations, two explicitly optional, 28 conditional (same-data peer or update lifecycle), one unresolved standalone GetDeviceConfiguration. Derived mandatory is not a literal label. Provider support and controller invocation distinct; verified same-provider/profile conditions only. No fault from false/unknown conditions. All six optional table markers retained. GetDeviceConfiguration example alone insufficient. No cross-service SMS peers or blanket subdevice support. Source-specific transport GET for bodyless, POST for typed request including empty InstallUpdate; not safety permission.

- GetDeviceInformation: MANDATORY
- SubscribeDeviceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceInformation","equals":true}]}
- UnsubscribeDeviceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceInformation","equals":true}]}
- GetDeviceConfiguration: UNRESOLVED
- GetDeviceStatus: MANDATORY
- SubscribeDeviceStatus: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceStatus","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceStatus","equals":true}]}
- UnsubscribeDeviceStatus: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceStatus","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceStatus","equals":true}]}
- GetDeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceErrorMessages","equals":true}]}
- SubscribeDeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeDeviceErrorMessages","equals":true}]}
- UnsubscribeDeviceErrorMessages: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetDeviceErrorMessages","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeDeviceErrorMessages","equals":true}]}
- RestartDevice: CONDITIONAL {"all":[{"fact":"same_provider.same_profile.same_update_job.accepted","equals":true},{"fact":"same_provider.same_profile.same_update_job.status_DeviceRestartRequired","equals":true}]}
- GetServiceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.SubscribeServiceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeServiceInformation","equals":true}]}
- SubscribeServiceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetServiceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeServiceInformation","equals":true}]}
- UnsubscribeServiceInformation: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetServiceInformation","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeServiceInformation","equals":true}]}
- GetServiceStatus: MANDATORY
- SubscribeServiceStatus: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetServiceStatus","equals":true},{"fact":"same_provider.same_profile.confirmed_support.UnsubscribeServiceStatus","equals":true}]}
- UnsubscribeServiceStatus: CONDITIONAL {"any":[{"fact":"same_provider.same_profile.confirmed_support.GetServiceStatus","equals":true},{"fact":"same_provider.same_profile.confirmed_support.SubscribeServiceStatus","equals":true}]}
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
- InstallUpdate: OPTIONAL
- RetrieveUpdateState: CONDITIONAL {"all":[{"fact":"same_provider.same_profile.same_update_job.accepted","equals":true},{"fact":"same_provider.same_profile.same_update_job.identifier_confirmed","equals":true}]}
- GetUpdateHistory: OPTIONAL
- FinalizeUpdate: CONDITIONAL {"all":[{"fact":"same_provider.same_profile.same_update_job.accepted","equals":true},{"fact":"same_provider.same_profile.same_update_job.identifier_confirmed","equals":true}]}
- FinalizeAllPendingUpdates: CONDITIONAL {"fact":"same_provider.same_profile.InstallUpdate.response_NoUpdatesAllowed","equals":true}

## Metadata and responses
Initial five fields optional; no defined replacement for absent UpdateID/UpdateTimestamp in reviewed lifecycle; URI omission explicitly preconfigured retrieval. Later ID/timestamp/URL requirements unchanged. Identifiable accepted job condition for Retrieve/Finalize is conservative audit policy, not an extra XML requirement or waiver of actual lifecycle duty. Controller polling may be used, 1–5 s when selected. Suitable file-transfer protocol rather than V2.2 HTTP minimum. No generated defaults. 17 response types, two generic sequence types, 15 choice types; exact OperationErrorMessage/IBIS-IP.string Value required, ErrorCode optional. No universal unsupported encoding or matcher authorized. CE-024, DRCOM10-002 and DMS-004/EV-127 remain unchanged; no duplicate identity.

## Gate
All 34 V2.4 rows reviewed; 33 resolved. Cumulative 194 recorded, 160 reviewed, 150 terminal, 44 unresolved (10 previously reviewed and 34 V2.3 authority gap). Zero automated probes, no new XSD or XML instance tests, no manufacturer release. Added six negative controls, 109 expected. Full schema and handoff gates pending. No ai-mem update before terminal closure.

## Substantive gate closure

Exact substantive HEAD `029a4a29b2eeb84b5164bd65b0ee673f1017466d`; schema run 46899866508, handoff 46899866631, both SUCCESS. Independently downloaded artifact 15611913736, 96587 bytes, SHA256 `62f5721636c651d0b6b9cff84c251a5b4cab67f10afabb278edca606b0bf5873` matches GitHub digest; CRC PASS. All 26 CSV checks and corresponding status files exit zero. Operation obligation log: 6556 OK assertions including 109 rejected negative controls. Historical findings unchanged. Terminal closure commit records these verified results; final gates and final artifact verification are separate outstanding checks. No ai-mem publication before final gates. Next: DMS pilot closure review, not manufacturer release.
