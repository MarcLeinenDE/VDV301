# Phase C — SystemDocumentationService V1.0: historical embedded Common review

2026-12-06. PHASE-C-SDS-V10-TRANSFER-21. Parent 7834e1dd21b03c4015229983a9d9360f195c5600; renderer 47709191894 and handoff 47709192079 SUCCESS on exact parent.

## Independent original evidence

Artifact 16013030078, 3533283 bytes, locally computed SHA256 df75485f49a97683cd7c1ba8ffe7c02d291dd4788cc39994152014d70cd7a3c8 matches GitHub metadata; ZIP CRC clean. Manifest VDV301-2_V1.0_EN, official URL https://www.vdv.de/301-2ses.pdfx, SHA256 e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 /2403598 bytes matches actual canonical pin, evidence run 37895410420, 135 physical pages. All 17 PNG entries pp95–109,117–118 independently verified for SHA256, byte length, dimensions 1323x1871 and full decode. Ten actual pages opened individually and visually read:

|Page|Bytes|PNG SHA256|
|---|---:|---|
|98|265544|ac0913eabd1f16b9e00d38f8c0ed208944e3dddf05c1f7e8708308fdc6090829|
|99|241709|bfbf22d471b0ed8aef1134c0241249015c3112d0d4f79ff5f8a8fb0acf7e20a9|
|103|229865|b854f288eef807a7935e6bfcfee5d35a94280e798bd5d032bd385a1f4c2d034f|
|104|258997|afb92075fa4676194df24b15ae218d922c1e2c24d4f052c5a0d6417e12f6b394|
|105|280552|a978deff9566dbc6e2b473b9d5655562fc32d634415004a4eb0a9590df1ff78c|
|106|207566|022ce0f8f513e91cbea98514248e8a56552499d335719d180283a9d2ea576156|
|107|270678|a123f98004adf1e0b76edc08d3e7135910663da7dd55f879d0cb431501cf2a9e|
|108|247544|b8f346681c2bdd6e473e3c6f6454308c20b0ce926cd9e5015f9f0027db66a62f|
|109|200120|576d76bf65412c7b170fb76afb92d7fea1e3129f40a50e087e8fd7c63547dd93|
|117|196053|928ebd97d4e84267a13abae85011b317a04d6be39146848b580a07c7585898dd|

pp95–97,100–102,118 technically verified but not newly visually read; navigation shows no direct target structures for this checkpoint. Raw PDF not locally rehashed. SDS-specific cumulative five distinct archives, 38 distinct verified PNG entries/source-page pairs, 35 actual visual views (four repeated EN service pages), 31 distinct visually inspected source-page pairs. No new credit for earlier other-service visual inspections.

## Actual historical body versus selected schema

Freshly read selected actual Common V1.0 blob 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c and Enum V1.0 a9bea5bc73003ed91ded8519db06c32c4067831d. Exact historical service remains selected 8995c4a230bf81d5e47b9313ee7725ff3cd4b7b5. No XSD substitution.

- p98 §§10.9/10.10 Tables133/134: DataAcceptedResponse displays both DataAcceptedResponseData and OperationErrorMessage as ordinary 1:1 rows, no Choice notation. Exact Common has mandatory exclusive xs:choice, existing DRCOM10-002. DataAcceptedResponseData mandatory TimeStamp and DataAccepted, optional ErrorCode and ErrorInformation agree. Immediate Store request acknowledgement only; no callback ACK from this general data-reception structure.
- p98 §10.11 Table135 DataVersion required DataType IBIS-IP.string and VersionRef IBIS-IP.NMTOKEN matches selected structure. p99 §10.12 Table136 DataVersionList 1:* is a separate container, not the StoreLogMessages request's 0:* DataVersion field. No inferred nonempty store requirement.
- p99 §§10.15/10.16 Tables139/140 DeviceSpecification required DeviceClass and DeviceID, DeviceSpecificationList 1:* DeviceSpecification, match selected actual types. Both configuration lists must contain at least one entry under selected V1.0 XSD; distinguish status-list 0:* issue from prior SystemManagement.
- p103 §10.32 Table156 LogMessage mandatory MessageProvider of DeviceSpecification and MessageBody of Message. Exact Common LogMessageStructure has mandatory MessageProvider and Message (not MessageBody), existing CE-021. p104 §10.33 Table157 Message required Message-ID, TimeStamp, MessageType, MessageText matches selected type. No alias, no new XML-instance case. Distinguish log Store's LogMessage wrapper from Retrieve response Message list.
- p104 §10.37 Table161 outer ServiceName of ServiceSpecification and Device; actual selected ServiceIdentificationStructure outer Service and Device mandatory. Existing CE-022, self-reference to 10.37 for ServiceSpecification not correct actual §10.42; retained as historical candidate per prior SystemManagement review. p105 §10.42 Table166 requires ServiceName and IBIS-IP-Version, explicitly systemwide identity needs device. p105 §10.40 Table164 ServiceInformation includes Autostart (via DMS, not management); different structure. p106 §10.45 Table169 ServiceStartList mandatory ServiceIdentification 1:*, matches selected ServiceStartListStructure. Separate actual ServiceStartStructure has ServiceIdentification and Autostart but is not selected list item; do not inject Autostart into SDS configuration list.
- p107 §10.51 Table175 SubscribeRequest and p109 §10.57 Table181 UnsubscribeRequest require Client-IP-Address, optional ReplyPort and literal Reply-Path. Exact Common uses ReplyPath, existing CE-025. p108 §10.52 Table176 and p109 §10.58 Table182 immediate response explicit Choice Active or OperationErrorMessage, exact selected structure, no Heartbeat or callback ACK. Distinct request/response types, no invented roots. Historical aggregate separately provides generic globals, selected service/Common closure not equivalent.
- p117 §12.21 Table223 SystemDocumentationInformationEnumeration exact four selected values ErrorMessage, StatusMessage, WarningMessage, All. This filter enum does not establish log retention, ordering, count-range, or semantics of empty results. §12.19 Table221 also confirms both historic service names and missing PCS value in selected enum (already scoped DR3012GC24-004); §12.20 Table222 lists starting which selected V1.0 enum lacks, previously observed candidate, not an SDS message type. Do not mix service states, log message types and error codes.
- Exact selected IBIS-IP.int wrapper Value xs:int mandatory and optional ErrorCode reconfirmed; EN p89 Table107 literal xs:int remains candidate discrepancy with DE and XSD, later Base also xs:int. Embedded primitive wrapper and MessageType/ErrorCode enum body (pp112/115/116 or exact locator) still to review from earlier pinned archive or fresh request; no fresh visual claim here.

Read actual semantic classification and source locator entries CE-021, DRCOM10-002, CE-022, CE-025: known findings retained with exact selected scope; historical embedded bodies corroborate, no automatic finding-scope promotion. Existing historical executable tests retained, not newly executed here. No new IDs, aliases, XML tests, runtime matcher, mandatory provider availability or endpoint duty.

## Next bounded step

Request COMMON_V1.0 (05/2017) pp9–11,15–18,20,22,24,26–30, canonical pin a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf /892769 bytes. Navigation based on exact prior locators and earlier reviewed selected Common report; final section locators only after reading actual body. Target DataAcceptedResponse/data, DataVersion, DeviceSpecification/List, LogMessage/Message, ServiceIdentification/Specification/StartList, subscription structures, class and log/filter/error enums. Then fill any missing embedded Common wrapper/enum pages and later Common V2.0/V2.1 documentary comparisons as relevant, independent historical startup/roles/general duties. Six operation rows remain evidence-only, one triplet; accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes. Full gates and checked memory PR only after accepted transfer.
