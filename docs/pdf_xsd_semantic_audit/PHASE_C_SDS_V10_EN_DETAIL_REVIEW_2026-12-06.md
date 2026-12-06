# Phase C — SystemDocumentationService V1.0: original EN service inventory and detail review

2026-12-06. PHASE-C-SDS-V10-TRANSFER-21. Parent 206783a07ecdf058b99a5bd54ca4edec7284e13b, renderer 47698669602 and handoff 47698669594 SUCCESS on exact parent.

## Independent original page evidence

Artifact 16007894040, 951577 bytes, locally computed SHA256 8b42f144dc0be5b64135de166599fddc9605d2e7bd414eec8aef3f008f949663 equals GitHub metadata; ZIP CRC clean. Manifest VDV301-2_V1.0_EN, official URL https://www.vdv.de/301-2ses.pdfx, SHA256 e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 /2403598 bytes, canonical pin evidence run 37895410420, 135 physical pages (printed denominator 134). All four PNGs independently matched digest, byte length, dimensions 1323x1871 and fully decoded; each actually opened and visually read. Physical and printed page numbers agree. Raw PDF not locally rehashed.

| Printed page | PNG bytes | SHA256 |
|---|---:|---|
|86|278491|aed7ed1880d8a7f1f82fc839c051f39dcd027288c7c761b1e9c8de7d31f956c2|
|87|214598|8662de4319a2ee48a9689bbdf982b49ce8bf30dd4047415885f4c2913e3472fe|
|88|275526|c9bce23ac4f0eaf8cfe873982fd6735b22c71bc25723caffe3499eaba7523ae1|
|89|268229|2730117d4cacae6ee5717dfff4778e822bd0737a7cc71a404a47fede0eafdf35|

SDS-specific fresh evidence: one archive, four verified PNGs, four visually inspected pages. Earlier historical artifacts are not counted as new inspections. p86 and p88 match prior reported fingerprints for DR3012V20-004 and DR3012-003.

## Actual original EN body and inventory

p86 §9.9 SystemDocumentationService: documents system/device status, provides initial configuration, automatically started by device on which it runs, implementation required as HTTP service. Scope of provider minimum and presence to be evaluated against original startup clauses separately; no inference that six operations individually mandatory. p89 §9.10 SystemManagementService explicitly connects to exactly one SystemDocumentationService; upstream client relationship, not independent proof of all SDS endpoint obligations.

p87 §9.9.1 Operations of the SystemDocumentationService, Table 102, six operation rows, none marked optional. Literal names and type names:
| Operation | Request (documented) | Immediate response (documented) | Actual detail locator |
|---|---|---|---|
|GetSystemConfiguration|none (-)|SystemDocumentationService.GetSystemConfigurationResponseStructure|pp87–88 §9.9.2, Tables103–104|
|SubscribeSystemConfiguration|SubscribeRequestStructure|SubscribeResponseStructure|p88 §9.9.3, cross-ref 10.51/10.52|
|UnsubscribeSystemConfiguration|UnsubscribeRequestStructure|UnsubscribeResponseStructure|p88 §9.9.4, cross-ref 10.57/10.58|
|StoreSystemConfiguration|SystemDocumentationService.StoreSystemConfigurationRequestStructure|DataAcceptedResponseStructure|p88 §9.9.5, Table105, §9.9.5.2|
|StoreLogMessages|SystemDocumentationService.StoreLogMessagesRequestStructure|DataAcceptedResponseStructure|p88 §9.9.6, Table106, §9.9.6.2|
|RetrieveLogMessages|SystemDocumentationService.RetrieveLogMessagesRequestStructure|SystemDocumentationService.RetrieveLogMessagesResponseStructure|p89 §9.9.7, Tables107–109|

One documented SystemConfiguration triplet only. Store and Retrieve are not additional triplets. Do not copy SystemManagement DeviceStatus/ServiceStatus groups. Get bodyless explicitly in §9.9.2.1; other method details still require independent general convention evidence. Six operations documented, not yet canonical rows or classified duties.

## Selected XSD comparison against actual tables

Selected original 1.0 service blob 8995c4a230bf81d5e47b9313ee7725ff3cd4b7b5, Common 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c, Enum a9bea5bc73003ed91ded8519db06c32c4067831d already freshly verified in preparation. No service global or local group element in selected service file. Historical aggregate five global and five group-local service declarations; types and roots remain separate. No implicit aggregate import.

- p87 Table103: Get response exclusive SystemConfiguration (SystemDocumentationService.SystemConfigurationData) or OperationErrorMessage (IBIS-IP.string), matches selected service type. p88 Table104: required TimeStamp, ServiceStartList and DeviceSpecificationList, optional literal PDF HertbeatIntervall (xs:duration); selected actual XML HeartbeatIntervall of IBIS-IP.double. Exact existing DR3012-003, not new finding or alias. Configuration field described as cyclic SystemManagement request value, not generic subscription heartbeat. Common list reference sections 10.45 and 10.16 to be independently reviewed; no inferred Autostart member in selected ServiceStartList.
- p88 Table105: required ServiceStartList and DeviceSpecificationList, no TimeStamp, optional PDF HertbeatIntervall xs:duration; selected HeartbeatIntervall IBIS-IP.duration. Identifier mismatch only for this structure. §9.9.5.2 explicitly immediate DataAcceptedResponseStructure acknowledgement, cf.10.9; not callback acknowledgement. Store writes system configuration, no automatic probe.
- p88 Table106: LogMessage 0:* and DataVersion 0:*; matches selected sequence, no independently stated nonempty request constraint. Ref 10.32 and 10.11. §9.9.6.2 explicitly DataAcceptedResponseStructure for acknowledgement of this request, cf.10.9. Store is state-changing even when schema allows empty lists; no automatic probe.
- p89 Table107: InformationType 1:1 SystemDocumentationInformationEnumeration, NumberOfEntries 1:1 xs:int in PDF; selected IBIS-IP.int wrapper, not bare xs:int. Preserve literal comparison as candidate observation pending DE/Common and existing finding reconciliation; no new finding identity, alias or executable rule. No inferred positivity, retention, filtering order or zero-result semantics. Table108 exclusive LogMessageData or OperationErrorMessage, matches selected type. Table109 required TimeStamp, Message 1:* (ref 10.33), matches selected type; no inferred response to empty log store.
- p88 §9.9.3/4 reference generic structures as actual chapter links; original selected Common type-only request/response, no generic standalone global roots. Must independently read actual embedded Common §§10.9,10.11,10.16,10.32–33,10.45,10.51–52,10.57–58 and enumeration before final duty and transport decision. No callback root/HTTP or XML ACK/interval inference from immediate response or configuration field.
- Separate common response choices: immediate Store DataAcceptedResponseStructure is explicitly documented for these two requests; actual Common error/data wrapper and optional error code fields must be preserved, no universally unsupported matcher.
- Historical EN p86 correctly spells service name, positive control for DR3012V20-004; existing findings unchanged. p89 transition confirms complete end of SDS section.

## Next step

New DE V1.0 original renderer pp63–66, exact source pin 2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75 /1790447 bytes. Verify all images and compare six inventory rows, detail names/types/roles, presence and Store response references independently. Later Base versions and selected/embedded Common, general conventions and actual startup duties still outstanding. Preserve accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes. No XSD/catalog/registry/runtime or canonical obligation changes; no new XML-instance execution. Full gates and terminal handoff/ai-mem only after transfer.
