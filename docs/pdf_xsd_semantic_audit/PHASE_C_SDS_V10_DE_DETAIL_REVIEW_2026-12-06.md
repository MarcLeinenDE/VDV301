# Phase C — SystemDocumentationService V1.0: independent original DE body and EN comparison

2026-12-06. PHASE-C-SDS-V10-TRANSFER-21. Parent 27556557334bf618a2aeb920c35d175dbaec38a8; renderer 47699961573 and handoff 47699961589 SUCCESS on exact parent.

## Original page verification

Artifact 16009185844, 851555 bytes, locally computed SHA256 3d44d08d146567f101a1e50f71b38e4aaf2c5067ce0ba136a53f0ac336106891 matches GitHub metadata; CRC clean. Manifest VDV301-2_V1.0_DE, official URL https://www.vdv.de/301-2sds-v1-0.pdfx, SHA256 2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75 /1790447 bytes, canonical pin run 33752224704, 86 physical pages. All four PNGs independently matched size, hash, dimensions 1323x1871 and fully decoded; all four actual images opened and visually read, printed/physical numbers agree.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|63|213771|c24bead10e953a31c84d719f878092ebb32521182514cb9fc61e3df9e5c02248|
|64|196360|2124ec4d16d9aefe9eca9a4d5004a7607fa7b41fc4bfa7caef37a47b64edb032|
|65|273170|63c2831befadec54455e5955a551bd10a25990dc87400bb091b68f4b568bf1a0|
|66|249432|7beadffd8407352e0c1424d7acb7556c905bb88b22ff649288312f18415e4def|

Also independently reopened original EN archive 16007894040: CRC clean, all four original PNG entries hash/length/dimensions/full decode matched its manifest again and all four freshly extracted PNGs visually reread. An older local extracted p89 copy was 316888 bytes, SHA256 f062363b912fc0911ddfdfc1b3a706412fe8bb0d0df490ff297909ed5178a6ed, not the manifest entry; cause unknown. Discarded it as byte-identity evidence and used fresh archive extraction (p89 268229 bytes SHA256 2730117d4cacae6ee5717dfff4778e822bd0737a7cc71a404a47fede0eafdf35). Visual conclusions unchanged; no claim that the nonidentical derivative is the original entry. DE p65 new render differs in hash from historical EV129 p65; same pinned source, actual visible evidence independently confirms existing finding, do not claim identical image bytes. SDS-specific cumulative two distinct archives, eight distinct verified PNG entries and eight distinct source pages, twelve archive-backed visual page views (four repeated EN pages). No fresh local raw PDF hash claim.

## Actual DE body

p63 §7.2 Dienst SystemDocumentationService: system messages documented and system configuration made available; HTTP service chosen to secure information transfer, starts automatically on configured host when application executes. Correct heading but prose spelling SystemDocumenationService preserved in existing DR3012V20-004, EN p86 correctly named. General presence architecture and client duties remain to be separately assessed. p66 §7.3 begins SystemManagement, not another SDS operation.

p64 §7.2.1 Tabelle23: six unmarked rows; names and request/response type strings match independently reread EN Table102. No individual duty established merely by inventory. Detailed locators:
|Operation|DE original|EN original|
|---|---|---|
|GetSystemConfiguration|pp64–65 §7.2.2 Tables24–25|pp87–88 §9.9.2 Tables103–104|
|SubscribeSystemConfiguration|p65 §7.2.3|p88 §9.9.3|
|UnsubscribeSystemConfiguration|p65 §7.2.4|p88 §9.9.4|
|StoreSystemConfiguration|p65 §7.2.5 Table26; response §7.2.5.2|p88 §9.9.5 Table105|
|StoreLogMessages|pp65–66 §7.2.6 Table27; response §7.2.6.2 p66|p88 §9.9.6 Table106|
|RetrieveLogMessages|p66 §7.2.7 Tables28–30|p89 §9.9.7 Tables107–109|

Get explicitly no request structure. Tables24/25 exclusive response with SystemConfiguration or OperationErrorMessage; mandatory TimeStamp, ServiceStartList, DeviceSpecificationList; optional PDF HertbeatIntervall IBIS-IP.duration. Table26 same lists without timestamp and optional PDF typo/duration. Selected historical XSD uses HeartbeatIntervall double in configuration data, duration in Store request; preserve existing DR3012-003 (identifier/type mismatch in Get data, identifier only in Store). This interval is for SystemManagement heartbeat query, not a subscription heartbeat. Subscribe and Unsubscribe detail points to VDV301-2-1 with no explicit edition; actual selected Common V1.0 remains controlling, embedded EN reference sections separate. Both Store responses explicitly DataAcceptedResponseStructure in Table23; §§7.2.5.2/7.2.6.2 refer to general information-transfer response in VDV301-2-1. EN §9.9.5.2/6.2 directly names DataAcceptedResponseStructure. Immediate request acknowledgement only; no callback ACK inference. Table27 LogMessage 0:* followed by DataVersion 0:*, no nonempty requirement established. Selected types unchanged.

## Independent comparison candidates

1. DE p66 Table28 InformationType 1:1 SystemDocumentationInformationEnumeration (reference §9.10) and NumberOfEntries 1:1 IBIS-IP.int. EN p89 Table107 literal xs:int, selected service blob 8995c4a230bf81d5e47b9313ee7725ff3cd4b7b5 actual IBIS-IP.int. Selected Common V1.0 exact wrapper sequence mandatory Value xs:int plus optional ErrorCode ErrorCodeEnumeration. Not interchangeable with bare scalar. DE agrees with selected XSD; EN type-label discrepancy, compare later actual bodies and embedded Common before any scope assessment. No inferred positive range, ordering, retention, zero-result semantics or unsupported representation.
2. DE p66 Table29 correct choice LogMessageData (SystemDocumentationService.LogMessageData) or OperationErrorMessage. Immediately following Table30 literal header AND caption SystemDocumentationService.SystemConfigurationData, description copied from system configuration, but actual members TimeStamp 1:1, Message 1:*. EN p89 Table109 actual correct LogMessageData header and caption, identical member roles; selected XSD LogMessageData correct, distinct SystemConfigurationData has other members. DE internal table reference mismatch, not a second XML type, no alias. Compare later Base editions and existing findings before any scope assessment.
3. Targeted actual frozen semantic classification and source-locator registries searched for NumberOfEntries, LogMessageData, Tabelle30/Table109. No matching specific SDS record identified (unrelated DRCOM10-004 Table30 match). Not exhaustive identity proof; keep both as candidates, no new IDs, no new executable test or runtime matcher.

## Next

Request Base V2.0 pp98–102, exact source pin fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 /2374295 bytes, to include introduction/inventory and full detail transition. Check original bytes and visible pages before assigning locators; then Base V2.1, Common and architecture/general operation conventions. Six rows still staged only in evidence, one documented SystemConfiguration family, no normative classifications yet. No XSD/catalog/registry/runtime changes or new XML instance execution. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged.
