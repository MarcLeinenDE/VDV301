# Phase C — SystemDocumentationService V1.0: historical wrapper and enumeration completion

2026-12-07. PHASE-C-SDS-V10-TRANSFER-21. Parent ae4a8991f179e8d8f241b4125e8e61e4f123e1ba; renderer 47715507478 and handoff 47715507552 SUCCESS on exact parent.

## Independent original evidence

Artifact 16014074880, 1230034 bytes, locally computed SHA256 9be35cafcfa6c26cab93aebe6423b5e634e4b1ea5022a4605b01cc4743b462da matches GitHub metadata; ZIP CRC clean. Manifest VDV301-2_V1.0_EN, official URL https://www.vdv.de/301-2ses.pdfx, SHA256 e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 /2403598 bytes matches actual canonical source pin, evidence run 37895410420, 135 physical pages. All seven PNGs independently verified SHA256, size, full image decode and dimensions 1323x1871; all seven displayed directly from verified archive entries and visibly read. Printed and physical page numbers agree (printed denominator 134). Raw PDF not locally rehashed.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|110|211882|9fd37c29c18dd9dc77b9a6ed5aa89657be080260eeb8b899297b09a6f3780fe3|
|111|209212|c47ac4848946aa13b5f5c8ffdd2125ec9c38b1a4234f5b06de153698e5bb1a84|
|112|220923|c3bb3dafcf39a3494a3890a889cf9295a35423998f81e59a4a41c113643b4a87|
|113|170496|27518e452803f7a03ea966b14ecfa55d00221958a22aef266a032d1d025d4df0|
|114|197223|b733ce90d6fbeb221c3a3786ee9268b3c30ecfb5885c15119c7c6c8f6ff327e1|
|115|185939|dbaf32938a5534e169416f206e891e2aab1fe0b0d2fcfa1cb1a4bcdcf755dbb6|
|116|183099|7ca4f2e069b9356587091854e11006f0c64c268ab18615e20d1327e446eb6cf1|

SDS-specific cumulative seven distinct archives, 60 verified PNG entries / distinct source-page pairs, 57 actual visual views including four repeated EN service pages, 53 distinct visually inspected source-page pairs. pp110–113 complete historical special types; p114–116 relevant enumeration checks. Other-service tables on these pages not a new audit of other services.

## Historical original wrapper body

Actual EN pp110–112 show distinct special IBIS-IP data structures with Value mandatory and ErrorCode optional:
- p110 §11.2 Table187 IBIS-IP.boolean Value xs:boolean.
- p111 §11.5 Table190 IBIS-IP.dateTime Value xs:dateTime; §11.6 Table191 IBIS-IP.double Value xs:double; §11.7 Table192 IBIS-IP.duration Value xs:duration; §11.8 Table193 IBIS-IP.int Value xs:int.
- p112 §11.10 Table195 IBIS-IP.NMTOKEN Value xs:NMTOKEN and §11.13 Table198 IBIS-IP.string Value xs:string.

All seven actual selected Common V1.0 types are complexType sequence with the corresponding Value 1:1 followed by ErrorCode ErrorCodeEnumeration 0:1. Thus EN service p89 Table107 literal NumberOfEntries xs:int is not identical to the wrapper explicitly defined in the same publication p111 Table193; DE p66 Table28 agrees with selected service XSD IBIS-IP.int, Base V2.0 p101 Table33 and Base V2.1 p114 Table58 retain primitive label. Candidate evidence only; no new finding identity, XML normalization, instance test or range constraint. Historical p111 wrapper definitions also explicitly distinguish double and duration; DR3012-003 remains controlling for HeartbeatIntervall double/duration split, no aliases or subscription heartbeat inference.

p114 §12.3 Table205 DeviceClassEnumeration 13 values as previous selected review. p115 §12.9 Table211 lists DataEstimated, FaultData, NoScheduleDataAvailable, DeviceMissing, NoServiceResponse, ImportantDataNotAvailable, DataNotValid, seven exact selected values; no OperationNotSupported. p116 §12.17 Table219 MessageTypeEnumeration Status, Warning, Error; distinct from SystemDocumentationInformationEnumeration in p117 §12.21 Table223 (four filter values), as previously independently checked. p116 §12.14 Table216 documents IBIS-IP-VersionEnumeration 1.0, not a reason to replace selected ServiceSpecification NMTOKEN. No unsupported encoding, retention, filtering order, zero-result, count or provider obligation inference. Other historical types/enums not relevant to SDS not newly classified.

## Independent scoped structural comparison

Fetched actual selected Common V1.0 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c, later V2.0 8608e3dcd665c197c34da7f6ec6af5a3758da164 and comparison V2.1 05977c9f86c7c9dd0b48f36a4a4e9be32e94659e. Extracted named xs:complexType body independently for each, guarded existence in all three, compared full type text after removal of inter-tag whitespace and whitespace normalization. All 21 scoped named types match across three files: IBIS-IP.boolean/dateTime/double/duration/int/NMTOKEN/string, DataAcceptedResponseStructure, DataAcceptedResponseDataStructure, DataVersionStructure, DeviceSpecificationStructure, DeviceSpecificationListStructure, LogMessageStructure, MessageStructure, ServiceIdentificationStructure, ServiceSpecificationStructure, ServiceStartListStructure, SubscribeRequestStructure, SubscribeResponseStructure, UnsubscribeRequestStructure, UnsubscribeResponseStructure. This does not establish full closure equivalence or identical enumerations; selected SDS V1.0 and later SDS V2.0 retain exact dependency routes. No Common V2.1 substitution for SDS V2.0 even in Base V2.1 publication. Existing CE-021/022/025 and DRCOM10-002 retained. No new XML instance test.

## Next bounded step

Request COMMON_V2.0 pp16–18,22–25,28,30,32,34–37; exact source pin 23806f025d0412c1b5f9c2ac98ee3cd0c1c08cc97aba4f0dd2eb88c485182088 /946088 bytes. Existing canonical source locators DRCOM10-002 p16 §2.9 Table9, CE-021 p22 §2.32 Table32, CE-022 p24 §2.37 Table37, CE-025 p28 §2.54 Table54 and p30 §2.60 Table60 are navigation anchors; remaining actual body locators to confirm after viewing, including later log and filter enums. Prior SystemManagement comparison read for navigation only, no extra visual credit. Then COMMON_V2.1 targeted comparison; complete architecture/startup and general role duty assessment. Six documented operations and one triplet still evidence only. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes or new finding IDs. Full gates and checked ai-mem milestone only after accepted transfer.
