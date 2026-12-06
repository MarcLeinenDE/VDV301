# Phase C — SystemManagementService V1.0: selected Common publication status and identity review

2026-12-06. PHASE-C-SYSMGMT-V10-TRANSFER-20. Exact parent 4ab6415888fc159a8384d88d487661093f23529b. Handoff 47663249694 SUCCESS and pinned COMMON_V1.0 renderer 47663249775 SUCCESS. No canonical catalog transfer yet.

## Independent original render evidence

Reacquired five archive ZIPs. Local SHA256 and size match fresh GitHub metadata, CRC clean. All 24 contained PNG entries verified against each render_manifest.json for SHA256, byte size, dimensions and full PNG decode. Exact source COMMON_V1.0 (VDV-Schrift 301-2-1, 05/2017) pin a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf / 892769 bytes / 36 physical pages. Raw PDF not locally rehashed. All source manifests resolve same exact pin; no XSD substitution.

| Run | Artifact | ZIP bytes | ZIP SHA256 | PNG count |
|---|---|---:|---|---:|
|47663249775|15993528414|889627|491b9713b62850288a7aa507a2236d135b5688d3a54dfd083c872a42483adfe2|5|
|47505655589|15927145558|1005888|06904c9933c4ab9baabda2c20f243658989cdc18b06421734337b916a1922787|7|
|41625122454|13225488128|904927|1e95263503e6698d83a2c0648e809f8d7a9a6109524df50d19e0fb07498c6080|6|
|47508879799|15928280291|613194|e64e544dc91a1e81eada9e21df707ba9e26e8a65aaf4b08a9905bf7e49a1f701|5|
|47570168450|15953464095|191278|af16df54dec435d2efecc273e32967824ec61dcb3598e566ef4cb95f39541085|1|

Actually visibly opened eleven distinct pages (the five newly rendered and six reused):
p10 cc3d1acda7574f3b43e8f355dfb1559c37734381d7b4af6ebb85bc2022ed1df1;
p11 0cf204e44bc6b7192745dcee5653db31a81ba57cd394cdd9c795d78e39214953;
p17 593cd37a79eed0c61e636a05e9583e7e61ade329c726d9ee2d50380b85b735f0;
p18 1072f924d50e9797e9528cbe07732809e6bd856d51b5d7a7d074d67a7d30e848;
p24 ee51534a194187c06e19c87cc50d6aaae9352f4bfa107cae239674dfd142b012;
p25 1a2e04d5f907d95ff1e8326762c2f24a05977b4f497d97607544b6c4a65c7373;
p26 f2fbd64792a0036709815f715ac5fb9f5601f1ddff0b7491297e63c39d3fc471;
p28 b03493f622a524e4cba16b894b88eea05be60d727048b3c8a9b2a241473cbe2d;
p29 de600af5777c971d8ad23c1d96012c653657cba51dfaec8c207474ab42d7a042;
p20 7bfa01dfb7a860f9e37311d3b212383dd91fbac74541980be69d88bbea86ee2b;
p22 de535fb351244e7bf9b08ee48ab5effd71863707ffa70270688fa86bd2105c74.
Other contained pages verified technically only in this checkpoint. Cumulative preparation counts per previous reports plus this checkpoint: 19 distinct renderer archives / 127 PNG entries / 54 page views, 53 distinct source/page pairs (previous EN p47 repeat). Archive count includes reused artifacts newly examined within this SystemManagement transfer, not distinct new CI runs.

## Selected publication structure and scope

- p10 §1.14 Table14 DeviceInformation distinguishes nonchangeable device configuration data; DeviceClass reference §2.3. Not SystemManagement status response or endpoint duty.
- p11 §1.15 Table15 DeviceSpecification requires DeviceClass and DeviceID. §1.17 Table17 DeviceSpecificationWithState requires DeviceSpecification and DeviceState. §1.18 Table18 DeviceSpecificationWithStateList documents item 1:* while exact selected Common V1.0 allows 0:*. Existing CE-012, no new ID. Mandatory container in service Get response does not imply mandatory nonempty items.
- p17 visible Table37 Description of ServiceIdentification (continuation, section heading not repeated on this page) prints outer ServiceName with ServiceSpecification type and mandatory Device. Exact selected XSD uses outer Service, not ServiceName, existing CE-022. p17 §1.38 Table38 requires ServiceIdentification and ServiceState; §1.39 Table39 documents ServiceIdentificationWithState item 1:* and labels type ServiceSpecificationWithState (cf.1.43) instead of actual ServiceIdentificationWithStateStructure 0:*. Existing CE-018 and CE-019. These are separate cardinality and type/name issues; not authority to replace exact XSD, not full-system completeness assertion. Historical executable evidence EV-117/118 and EV-124 already referenced in frozen registry; no new execution asserted.
- p18 §1.42 Table42 ServiceSpecification requires ServiceName and IBIS-IP-Version, explicitly explains unique identification on a device and that systemwide identity additionally needs the device. Incorrect cf.0 in table is existing DRCOM10-007. §1.43 Table43 and §1.44 Table44 device-local specification/state distinct from system-level identification/state, not interchangeable. p17 §1.40 Table40 also distinguishes autostart via DeviceManagement rather than SystemManagement, supports historical source-specific startup architecture, not extra endpoint obligation.
- p20 §1.51 Table51 SubscribeRequest and §1.52 Table52 SubscribeResponse, p22 §1.57 Table57 UnsubscribeRequest and §1.58 Table58 UnsubscribeResponse: Client-IP-Address mandatory, ReplyPort and Reply-Path optional, selected executable ReplyPath (CE-025). Both immediate responses explicit exclusive choice Active or OperationErrorMessage. No Heartbeat or callback ACK. Selected exact Common has no generic global roots; historical aggregate separate. Explicit data notification example does not identify a callback root or interval.

## Enumeration boundary

p24 §2.3 Table64 DeviceClassEnumeration: 13 values match exact selected enumeration set. p25 §2.4 Table65 DeviceStateEnumeration defective/notavailable/running exact; no readyForShutdown in this publication. p26 §2.9 Table70 ErrorCodeEnumeration seven values DataEstimated, FaultData, NoScheduleDataAvailable, DeviceMissing, NoServiceResponse, ImportantDataNotAvailable, DataNotValid, no OperationNotSupported.
p28 §2.20 Table81 ServiceNameEnumeration includes 13 possible values, including PassengerCountingService, while selected V1.0 Enum contains 12 and omits that value. Both old management/documentation names are valid selected values; SystemMonitoringService not selected. This directly corroborates the missing-PCS enum boundary already preserved in DR3012GC24-004, without extending glossary finding scope or creating a new runtime rule.
p29 §2.21 Table82 ServiceStateEnumeration lists defective/notrunning/running/starting/standby. Selected Enum V1.0 a9bea5bc73003ed91ded8519db06c32c4067831d permits defective/notrunning/running/standby only. The same candidate discrepancy was directly observed in EN 2014 p117 §12.20 Table222 in previous checkpoint; 2017 Common now independently confirms persistence. Later exact V2.0/V2.1 enum adds starting, as previously verified from actual file contents. No automatic dependency replacement or lexeme alias. No new standalone finding ID, boundary promotion, or executable instance assertion; preserve candidate evidence pending complete source/version and identity review. Candidate evidence is not a new count or accepted runtime mapping. Absence of a starting-specific registry hit not proof of novelty. A later source or XSD with starting is not a selected V1.0 authority.

## Next bounded step
Render COMMON_V2.0 pp17–18,23–25,28,30,32–39 (navigation targets based on existing exact-source deep-read and locator reports; only actual visible body locators authoritative). Earlier raw/complete render archive 9722644456 no longer listed. Compare V2.0/V2.1 documentary structure and enumeration values for exact same families using pinned images and source-specific body locators. Reuse 2.1 archive 15935163567 and other existing exact render evidence where relevant, render missing targets. Then Base2.0/2.1 startup/system presence and general-convention evidence; complete individual duty review and build independent module/schema/validator, two conditional families. Historical exactly-one system presence scoped to running architecture, independent of six unmarked endpoint duties. All counts unchanged 10/39,223/189/161/62,47 groups,192 IDs,0 automatic probes; no new findings/aliases/roots/XSD/runtime changes. Full gates, terminal handoff and ai-mem milestone after actual transfer.
