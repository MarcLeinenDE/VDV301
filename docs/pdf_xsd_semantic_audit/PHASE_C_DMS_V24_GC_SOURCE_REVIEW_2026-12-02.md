# Phase C — DMS V2.4 remaining General Conventions original source review

Date 2026-12-02. Intermediate evidence for PHASE-C-DMS-V24-OBLIGATION-12, not normative obligation closure. Exact parent 95d3aa0c53027aa81ca7716386913afd232f4c0f. Pinned render 46884212740, job 143470954575, and handoff 46884212756 SUCCESS on that parent.

## Independent archive and source metadata verification
Official VDV301-2_GC_V2.4, VDV 301-2 01/2023, https://www.vdv.de/301-2-sde-v2.4-common-conventions.pdfx. Refetched canonical source-pin record: SHA256 048f805fe3ddc894556899a94e36ec1b5d93eea31b8cdc5a88fac5ad87235e4d, 1767094 bytes, pin evidence run 33179106915. Render manifest matches source ID, hash, byte size and pin evidence run; 84 pages, 160 dpi PyMuPDF, 1323x1871 px each. Successful CI steps for pinned source verification, independent source refetch/navigation verification, and upload. Raw PDF not included in this archive; no new local raw-byte rehash, distinguish from previous raw source review in PHASE_C_DMS_V24_OBLIGATION_PREPARATION_2026-12-02.md.

Independent connector download artifact 15604417046, 1899288 bytes; SHA256 26979f4ad55717bc3a6d502c2c92b30216c958ba4df85932ca208230aff357af equals GitHub digest. ZIP CRC test PASS, all 12 PNG SHA256 and byte sizes, dimensions and PIL decode verification PASS. Visually inspected all twelve original pages in six two-page composites, including printed page footers. Combined with earlier preparation: 20 distinct printed GC pages inspected across both reviews (three repeat pages 46,53,54). This is targeted review, not exhaustive review of the 84-page publication.

| Printed page | PNG SHA256 |
| --- | --- |
| 32 | 5b0c2c42a3412392266103751c66e9b88f3f393236265eac65d06b025b56d460 |
| 38 | 78f3536731bf39b7ea3524bb9402b3f69a76dfe9cf1bd585c0fa259a6af2058a |
| 40 | 9f9126ff257b5f11f79a0a9dfdcf6cf682fe6ec941df03c4336546e55a52842c |
| 45 | 62b817f3b237d4f92f81e6c051ad31a8ec25648843ebaf794e8dc72bba84708b |
| 46 | bb50fb55cade5478377f62681e4d1b16b53142ec30df8619f604b6a654dca6a3 |
| 47 | bc4e0138ee30fe733bdc96ba7534a6ef7b33216dda1faf5cdd3d2d3f3ed96c4c |
| 49 | 9bdd89f4532c2f1ab5f41d632b04062ad7ec9a1cf1b8e53e7b1415e6550b33de |
| 53 | 90912412d927675636921b234688b84ae037a10199cc1f2e092cc34bbb3871b1 |
| 54 | 1d7f98d69883eadc34b0b3fee3805d2f4430c6e30ffda7d216d6ab5771c32872 |
| 55 | 98e59971d42c8bd179b4a6379e32cb954be16efa7b014ad8f3b1678dc45710c1 |
| 58 | e1cc65fff48eaa9c8a0a12a6802480902cd0fd4b57686f0025b49e746b612efb |
| 63 | 453406f799f06bfaf2180c6ccffc4b9db9f683989565edd88541561a0b71fcd6 |

## Visible body evidence and boundaries
- p32 German continuation and p38 actual section 3.5 Publication of HTTP Services: GetDeviceConfiguration is used as the concrete HTTP address example, optional TXT path changes address, version TXT mandatory in English section. Example is supporting purpose evidence, not an isolated universal operation duty.
- p40 actual 4.1.1.1 Operationsaufrufe mit HTTP-POST and 4.1.1.2 Operationsaufrufe mit HTTP-GET; p49 4.1.1.2 Operation Calls with HTTP-GET and continuation of preceding POST convention. GetDeviceStatus example explicitly without request parameter; all Get operations use HTTP-GET. No request parameter does not alone establish safe automatic invocation for control operations. p40/49 4.1.2 naming conventions; Restart named as control verb on English page.
- p45/53 actual 4.1.4 Unterscheidung zwischen Get und Retrieve / Differentiation between Get and Retrieve: Get current valid data without request data, Retrieve passes dataset controlling response. Does not invent a Subscribe peer for every Get. p53 subscription monitoring: when monitoring offered, most recent data due no later than interval; omitted/zero Heartbeat means monitoring not offered; subscriber may renew on observed timeout, not mandatory universal renewal. Interval project-specific. Keep provider duties, consumer behavior and optional monitoring distinct.
- p45/53–54 actual 4.3.1 service states: notrunning, running, defective, starting, standby and dependency/discovery conditions. p46/54 service status individually retrievable from corresponding DMS. Distinguish purpose evidence from exact operation duty.
- p46/54 actual 4.3.2 Konventionen fuer Fehlermeldungen / Conventions for Error Messages: transport errors use TCP/HTTP/UDP, wrong address example HTTP 404; faulty XML request receives XML error information; missing/faulty data can require syntactically valid error-marked data. HTTP 404 alone cannot establish unsupported operation. The text concerns request/response at the service; do not extend it to an unspecified subscriber acknowledgement.
- p46–47/54–55 actual 4.4 Konventionen fuer die Datenstrukturierung / Conventions for Data Structuring: naming scheme for operation-specific structures, and general response convention of data or free error message as XML choice. Compare separately with exact selected candidate declarations and specialized generic Common responses (e.g. SubscribeResponse sequence, UnsubscribeResponse sequence, DataAcceptedResponse choice); do not enforce blanket choice or create aliases or inferred responses. Existing selected-XSD authority and findings remain unchanged.
- p58/63 version addressing examples and actual 5.2 Das Konzept des Systemstarts / The System Start Concept: distinct ports or paths for multiple versions (p58), autonomous start/monitor/termination, service publication, discovery and operation invocation. Example on p63 DMS on display controller, publication with CIS. No implication that every documented operation is mandatory.
- Prior 11-page source observations and Common V2.4 report retained. No normative row classification added; no new finding identity or instance tests. All 194/126/117/77 operation counts, historical 192/192 and zero automatic probes unchanged. No XSD, manifest, validator or workflow edits.

## Next
Review relevant SMS and architecture source applicability to the exact DMS V2.4 publication; verify original pages and pins before using them. Then independently classify all 34 DMS V2.4 operation obligations, including directional update lifecycle, optional InstallUpdate fields vs later required metadata, suitable transfer protocol and unresolved cases. No inherited V2.2 obligations, invented defaults, candidate promotion, automatic/live probes or synthetic roots. Full gates, terminal closure and ai-mem update only at completed milestone.
