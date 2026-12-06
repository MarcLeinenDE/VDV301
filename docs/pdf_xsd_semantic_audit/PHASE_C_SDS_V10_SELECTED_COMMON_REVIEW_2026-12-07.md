# Phase C — SystemDocumentationService V1.0: independent selected Common publication review

2026-12-07. PHASE-C-SDS-V10-TRANSFER-21. Parent 52ea7531ab69cf28a3bc7bff805b37038d5c6dca; renderer 47712283384 and handoff 47712283325 SUCCESS on exact parent.

## Independent original evidence

Artifact 16014246235, 2447870 bytes, locally computed SHA256 e54ef43dc47fdf0d4202139f3f18bb1af370957b159bfa8f11b3ac6398fe309c matches GitHub metadata; CRC clean. Manifest COMMON_V1.0, official URL https://www.vdv.de/301-2-1-sds.pdfx, SHA256 a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf /892769 bytes matches canonical source pin, evidence run 33275626001, 36 physical pages. All 15 PNG entries independently verified size, SHA256, full decode and dimensions 1323x1871. All 15 actual pages visually read via lossless paired images assembled from verified archive entries (p30 single image); printed/physical numbers agree.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|9|235318|e6c7650f67345ea4fccc62d31ee02e7ab205ab22405eaf08da3ef3987e45003d|
|10|191470|cc3d1acda7574f3b43e8f355dfb1559c37734381d7b4af6ebb85bc2022ed1df1|
|11|167945|0cf204e44bc6b7192745dcee5653db31a81ba57cd394cdd9c795d78e39214953|
|15|217830|c3b1a0dd568d237aa96a07ec2888b21b2c3ea005a157cbd5ab811cf06bc1efd8|
|16|212084|dcf093eb6e97b037d4828415065c8ac7f5bb74ec850eb5adf1d3ab8f140e9b76|
|17|227145|593cd37a79eed0c61e636a05e9583e7e61ade329c726d9ee2d50380b85b735f0|
|18|240463|1072f924d50e9797e9528cbe07732809e6bd856d51b5d7a7d074d67a7d30e848|
|20|166616|7bfa01dfb7a860f9e37311d3b212383dd91fbac74541980be69d88bbea86ee2b|
|22|201670|de535fb351244e7bf9b08ee48ab5effd71863707ffa70270688fa86bd2105c74|
|24|159707|ee51534a194187c06e19c87cc50d6aaae9352f4bfa107cae239674dfd142b012|
|26|148754|f2fbd64792a0036709815f715ac5fb9f5601f1ddff0b7491297e63c39d3fc471|
|27|154856|406c7c0f225de740ef0b269e04dceef370ae6ef9c4159e49047151147cdf17d6|
|28|155586|b03493f622a524e4cba16b894b88eea05be60d727048b3c8a9b2a241473cbe2d|
|29|155154|de600af5777c971d8ad23c1d96012c653657cba51dfaec8c207474ab42d7a042|
|30|109943|899edf6db888a5e6f51a9eb25b483f07c5f77d0ecd8c8abdab8f364ebccec6eb|

Raw PDF not locally rehashed. SDS-specific cumulative six distinct archives, 53 verified PNG entries / distinct source-page pairs, 50 visual views including four repeated EN service pages, 46 distinct visually inspected source-page pairs. No extra visual credit from other service milestones.

## Visible body comparison

Fresh read of exact selected Common V1.0 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c and Enum V1.0 a9bea5bc73003ed91ded8519db06c32c4067831d. The source registry identifies this Common publication V1.0; actual footer 05/2017. p30 §3.1 heading Version 1.1 lists Connection, DeviceSpecification and TripInformation/RouteDirection changes. Preserve that literal history separately, not authority to replace exact selected schema or infer a new service profile.

- p9 §§1.9/1.10 Tables9/10: two ordinary 1:1 response rows without Choice marker (DRCOM10-002); selected mandatory xs:choice of DataAcceptedResponseData or OperationErrorMessage. DataAcceptedResponseData TimeStamp and DataAccepted mandatory, ErrorCode and ErrorInformation optional, matches actual type. Context is immediate data receipt, not callback ACK.
- pp9–10 §1.11 Table11 DataVersion DataType/VersionRef mandatory. §1.12 Table12 DataVersionList 1:* is separate from StoreLogMessages direct 0:* field. p11 §§1.15/1.16 Tables15/16 DeviceClass and DeviceID mandatory, DeviceSpecificationList 1:*; matches selected. §1.18 Table18 status list 1:* vs actual 0:* (CE-012), not the SDS configuration list.
- p15 §1.32 Table32 MessageProvider and literal MessageBody 1:1. Selected LogMessageStructure MessageProvider and Message; CE-021. p16 §1.33 Table33 Message-ID IBIS-IP.int, TimeStamp IBIS-IP.dateTime, MessageType MessageTypeEnumeration, MessageText IBIS-IP.string all mandatory; matches actual.
- pp16–17 §1.37 Table37 outer ServiceName and Device, selected outer Service and Device mandatory; CE-022. p18 §1.42 Table42 ServiceSpecification requires ServiceName and IBIS-IP-Version; literal broken cf.0 existing DRCOM10-007. Device context required for system identity, not proof of actual availability. p17 §1.40 Table40 ServiceInformation Service and Autostart (via DeviceManagement, not SystemManagement). p18 §1.45 Table45 ServiceStartList only ServiceIdentification 1:*, matches selected; no Autostart in this list. Distinguish separate ServiceStartStructure from actual list item. No inferred system completeness.
- p20 §§1.51/1.52 Tables51/52 and p22 §§1.57/1.58 Tables57/58: mandatory Client-IP-Address, optional ReplyPort, PDF Reply-Path vs selected ReplyPath (CE-025); immediate exclusive Active or OperationErrorMessage. No Heartbeat or callback ACK. Exact selected type-only route, historical aggregate separately supplies roots; no implicit root adapter.
- p24 §2.3 Table64 exact 13 DeviceClass values. p26 §2.9 Table70 seven selected ErrorCode values DataEstimated, FaultData, NoScheduleDataAvailable, DeviceMissing, NoServiceResponse, ImportantDataNotAvailable, DataNotValid; no OperationNotSupported. p28 §2.17 Table78 MessageTypeEnumeration Status, Warning, Error exact; p29 §2.22 Table83 SystemDocumentationInformationEnumeration ErrorMessage, StatusMessage, WarningMessage, All exact. Distinct enum roles; no filtering order/retention/count range or unsupported encoding inferred.
- p28 §2.20 Table81 contains PassengerCountingService not present in selected Enum V1.0, previously scoped DR3012GC24-004. Both old management/documentation names are selected; p29 §2.21 Table82 starting absent in selected V1.0, previously recorded candidate, no new ID or scope promotion. p27 §2.14 Table75 documents IBIS-IP-VersionEnumeration 1.0, not replacement of selected ServiceSpecification IBIS-IP.NMTOKEN.

Historical 2014 body comparisons corroborated; no new XSD-instance test, no finding ID, alias, runtime matcher, scope promotion or individual duty. Both Store responses share type, not proof of identical wire roots. Selected Common V1.0 exact authority unchanged.

## Next bounded step

Request historical EN V1.0 pp110–116 (navigation range, exact locators only after body) to finish wrapper and MessageType/ErrorCode enum evidence, then later Common V2.0/V2.1 documentary comparison with exact later V2.0 selected dependency distinction, independent historical startup/roles/general duties. Original EN source pin e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 /2403598 bytes. Six rows still staged only in evidence, one documented triplet. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes. Full gates and terminal handoff/ai-mem only after transfer.
