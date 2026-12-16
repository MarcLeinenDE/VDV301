# Phase C — VDS V2.0 complete original service-source review

2026-12-16; PHASE-C-VDS-V20-TRANSFER-44; parent 61ebf3da29342b81876cf472cda6873255022f47. Exact pinned renderer49677776714/job153018645353 and independent depth-2 handoff49677776683/job153018645375 SUCCESS, actual logs read. Renderer retrieved official source and verified SHA256 c287df20d8225af2afcd37dfdb487eb4922b89ce78c287da91745d12b410c8a2,903444 bytes,20 pages; local verification covers the archived PNGs, not raw PDF bytes.

## Evidence integrity and complete visual coverage
All four actual ZIPs checked locally against known SHA256, size, CRC, source manifest identity/hash/size/page count, every PNG SHA256/size/dimensions, PIL verify and full decode. All20 distinct pages individually opened visually. New renderer requested the missing11 pages; previous nine from three verified run associations retained. No OCR. No visible deletion or strikethrough markings affecting active operation tables.

| Run | Archive | Bytes | Pages | SHA256 |
|---|---|---:|---|---|
|46236823105|15300452299|557295|1,4,11,12|15cb471cfda4edb9b2ec604d05487b0bfcd713d932cfd19b5a945be93a9ade78|
|46246080216|15304220277|445710|13–15|47c491708f991b98d06bf0c17355e5a1cb07a84850813ef2711f2cf2be002329|
|46268624009|15313405701|288455|6,10|4e40a476c5696b32a659d4676459f1d885d25c62697ac90828484ca17f73f21a|
|49677776714|16945077011|1259248|2,3,5,7–9,16–20|38d5e5372b3699e50addc9d85a6b3af522933a0a08d09a993614a5d7a38fcb57|

| PDF page | PNG SHA256 | Visible review |
|---|---|---|
|1|b57cdc5ceb1f661adb8fec6df14150f9ab57b1ea408edfeb0d821e37f557051e|Cover VDV301-2-13 V2.0 08/2019|
|2|ed34daf0b9be6a862949fde65563819712938c73e82b9cdba8830b6a648791a4|Blank|
|3|907ba60397d294a374562d962b8e43b3cf735d717ba39bcc4b3924b883b80ecf|Title/credits, explicit version/date|
|4|0b4d700395b3b3c42531ef2a92f0926ace1649aca598cb35d7aff8dfaa4356b9|DE/EN foreword compatibility1.0/2.x, general video context301-2-11|
|5|62478e5e52d98d50101a47a1ec040249d1a3ff3873f2a79f333ca502ba3c121d|Contents, six operation sections|
|6|39a90c6f18347bd47b7e389a48738a8ae8a42bb0fd04f07cea7e0a7ba375b871|Abbreviations, VDS-008|
|7|1479a5c4f59a9e66498ee516ed3c5f941312e40bfaa003a1097c3e7a287cc134|DE functions §1.1, Figure3|
|8|125d276455311f1d86500bb5485f7385bee614d7441deeec9cb6cb2c9cc18ef1|EN functions §1.1, Figure1|
|9|65cf995dd41b4d2289daf7a02fc844befd9e29baa1ec209734c3a283b60f4208|§2.1, Figure2, automatic default view|
|10|c472521203f5176bc36eea288340ee5635a77394aa6b2b942082004c343bba81|Trigger, architecture, addressing/protocols, configuration|
|11|7122054172c92b5d2241b7f5b6e00579bfcae0f14238083bff45a69074f6e8de|Common services VLS, identification, DMS/errors|
|12|f4d6cbef54b23d39a37b7e5debae0fd711cf0b3cc7380eef3b7bea2cef43da79|Startup/stop §2.5.4, Table1|
|13|ecfb9a4e97a9dde12403ea20efcc9b9b8af3cb491aee2f83fad9e5d2c5a64f62|Tables2/3, ListViewCapabilities|
|14|e73e726254b6be3db2526928daf39b5072df67f13e636fcb5b3150f12ecffbee|Tables4/5/6, SetVideoView, SetNextViewIndex|
|15|6afa77f84bbc71d92ad48502063dae65e6a7685db2cbe7e9014407b11fefad3c|Tables7/8, GetDisplayState, lifecycle clauses|
|16|9bb1da17a28310a4d0d41e96d357781865b658f8255852014b35c21b571fe82d|Seven references, bilingual version labels|
|17|efda04929a742f6d938be6bf296607875669062573ba99645f5041077f9dffb4|Figure list1/2 only|
|18|937db32507b7ce915e3e6a6d6b020cc575019bdcefe1f1805d51d368a754519b|Table list1–8 agrees with body|
|19|4b971f4dde0fe81a620230131b424a27de70f47967a020c17b447d21aaec0cef|Imprint|
|20|23c454b3eb255c96d2e52aedf435c4d358da5562daf8c6952b36f18ff8158e9a|Back cover|

## Independent service-body decisions (not yet final operation-duty classification)
p4: Compatibility with base1.0 and2.x is not executable substitution authority; retain VDS-001. pp7–8: on-/off-board display, combined image sources, sequences, optional OSD information; OSD configuration/customization stated, IBIS-IP control of OSD not included at this point. CVCU deployment possible, p10 recommended; no requirement that every OBU hosts VDS. p9: automatic start/default view configurable, stop deactivates display; Figure2 illustrates views and signal-driven sequencing, not universal mandatory camera layout, timing or reverse-view configuration. p10: triggering by IBIS-IP operations OR hardwired GPI, video device/application configuration outside service. IPv4/DNS-SD and TCP/UDP/HTTP prose, RTP/RTSP live video, UDP status prose. Preserve distinction between media/status transport and addressed XML operations; neither datagram-only classification nor exact callback transport inferred. No fixed port or blanket external protocol adoption.

p11 §2.5.1: VDS obtains source information via VLS; VLS must be used for intended control of streams/pictures/additional OSD information. This is a contextual dependency, not universal same-device VLS implementation or proof of a specific VLS operation duty. §2.5.2 service name, version, device type/ID, system-unique IP or DNS name, host, service name and ports/path (optional wording); exact TXT and transport conventions pending. §2.5.3 video application host implements DMS including operations; device type/ID/services announced to DMS, SystemManagementService and DMS start/monitor, GetDeviceStatus/SubscribeDeviceStatus error reporting. DeactivateDevice shutdown protection explicitly VRS-only. p12 §2.5.4 DMS once per device and automatic startup, DNS-SD publication after DMS; DMS StartService/StopService/RestartService lifecycle for display, VDS operations used as required. Keep p9 automatic start alongside p12 managed startup, do not infer further timing or universal order. DMS duties do not prove independent VDS endpoint duties.

p12 actual Table1 and pp13–15 establish six operations, no additional addressed operations:
| Operation | Request as printed | Response as printed | Evidence and provisional effect |
|---|---|---|---|
|ListViewCapabilities|None|VideoDisplayService.ListViewCapabilitiesResponseStructure|p13 §2.6.1 T2/3, query|
|SetVideoView|VideoDisplayService.SetVideoViewRequestStructure|VideoDisplayService.SetVideoViewResponseStructure|p14 §2.6.2 T4/5, control|
|SetNextViewIndex|None|VideoDisplayService.SetNextViewIndexResponseStructure|p14 §2.6.3 T6, control despite no transferred request data|
|GetDisplayState|None|VideoDisplayService.GetDisplayStateResponseStructure|p15 §2.6.4 T7/8, query|
|SubscribeDisplayState|SubscribeRequestStructure|SubscribeResponseStructure|p15 §2.6.5, lifecycle|
|UnsubscribeDisplayState|UnsubscribeRequestStructure|UnsubscribeResponseStructure|p15 §2.6.6, lifecycle|

No explicit individual mandatory/optional support column; final provider obligations and HTTP/ordinary family rules require separately reviewed applicable Base/Common. No automatic probe, even for bodyless SetNextViewIndex. Lifecycle clauses refer to VDV301-2 structures but do not name a wire root, callback QName, receipt, heartbeat or cadence. Do not invent service-qualified subscription roots or callback ACK.

## Exact selected schema versus printed tables
Previous verified official V2.0 closure unchanged. T2 ordinary mandatory ViewID and ViewName, only ViewType marked a/-1:1, no b peer. T3 eight enum values match. T4 both ViewID and Timeout ordinary1:1; timeout means display duration until next view, not hardware value limits. T5/T7 State a/-1:1, ordinary CurrentViewID1:1 and OperationErrorMessage0:1; T6 State a/-1:1 and ordinary OperationErrorMessage0:1, not both mandatory. Exact XSD makes each compositor one choice, optional error alternative for three response types allows empty content. Preserve existing VDS-002/003/004 advisory scope, no repair, no equivalence between structural validity and semantic success. T8 On/Off/InvalidViewID/InvalidOperation/NetworkError/NoSync matches exact state enum; InvalidOperation invalid/cannot process/switch impossible is not uniquely OperationNotSupported; NetworkError is unavailable camera, not universal HTTP/network diagnosis; NoSync source synchronization error. User-definable error text not a capability verdict. Four incomplete choice presentations retained under VDS-006; leading-minus notation valid, no negative cardinality claim. VDS-005 historical generated Word residue absent at corresponding V2.0 loci. VDS-008 terminology confirmed p6/10. Prior EV103 evidence retained, no fresh XML execution here.

## Reference and figure observations requiring identity disposition
p16 reference4 EN VDV301-2 explicitly V1.0, DE undated generic; reference5 Common undated. Foreword compatibility is broader. Exact selected Common2.0 closure remains separate from documentary target; no assumption of GC2.2 applicability or TSD-006 dated Common identity. p16 refs6/7 DE VLS/VRS v1.0, EN v1.1 with additional 1.0, both05/2017. Existing VDS-007 concerns incoming VDS labels; VRS-009 concerns outgoing VLS/VDS labels in VRS. Reopened all192 semantic records and 4 documentation +13 other supplemental records; no exact VDS-host manifestation confirmed by these records. Candidate observations only, no ID allocated: (a) DE Figure3 on p7 vs EN Figure1 on p8 and Figure list p17 only1/2; (b) p10 §2.3 DNS-SD reference [1],[2] resolves to CEN/TS13149-7/-8 on p16 while VDV301 appears at3/4; investigate whether intentional indirect reference or incorrect locator; (c) outgoing VLS/VRS version-label inconsistency. Check VDS1.0 corresponding body/list/references, existing VLS/VRS identity relationships and intended reference scope before disposition; do not silently correct labels, renumber or create duplicate findings. No new normative obligation or finding finalized.

## Continuation
Accepted32/39,443 operations/400 reviewed/169 terminal/274 unresolved,100 ordinary+4 separate families, historical192, supplemental17 incl4 documentary/0 implemented, zero probes. No XSD, SDK, runtime, registry, workflow or dependency changes. Evidence-only checkpoint: verify exact depth-2 handoff, independently inspect applicable pinned Base1.0 DE/EN (document reference), Base2.0 and Common2.0 (selected executable closure context), dated Common if relevant; GC2.2 comparison only if justified, not presumed authority. Reconcile UDP status versus XML transport, provider duty, List versus Get family distinction, exact lifecycle types/root availability, error/ACK boundaries; dispose documentary observations with version/identity evidence before module. No analogical obligation transfer.
