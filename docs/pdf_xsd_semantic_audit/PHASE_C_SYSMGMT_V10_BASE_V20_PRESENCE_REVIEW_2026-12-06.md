# Phase C — SystemManagementService V1.0: Base V2.0 architecture and convention review

2026-12-06. PHASE-C-SYSMGMT-V10-TRANSFER-20. Exact parent 2564a7c76126c305f3cdc3b7c41692a0db5fea58. Handoff 47677935813 SUCCESS and pinned renderer 47677935804 SUCCESS on parent. Evidence checkpoint only, not canonical operation transfer.

## Verified original archive
Artifact 16000190115, 3944770 bytes, SHA256 56ea004bb5ee82b7baab4f6ce17747ec1de818ed9d392749a526a9a28619b9ab locally computed and matches GitHub metadata; CRC clean. Exact source VDV301-2_BASE_V2.0, official https://www.vdv.de/301-2-sds-v-2-0.pdfx, 115 pages, SHA256 fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 / 2374295 bytes, matches canonical pin (33752224704). No fresh local raw PDF SHA. All 19 requested PNGs size, SHA256 and complete PIL decode/dimensions 1323x1871 verified. All 19 visually opened in paired page views (p102 separately); printed page matches physical page.

| Page | PNG SHA256 |
|---|---|
|52|1862124c3005b1d9e60c5bfceb28412deb940f5e5bfbb1e9b1b6368beb772ac0|
|53|1b66ab3b6d266378a20901c9a907192fcfaaa4de309e4fdfa59400a3b48fc0e0|
|54|bded6064a70a9a69549fa179868040d452cedaa4db82c056659c4c47fe10953b|
|55|0756e7e76a74b6343106cbabf537690eb588aac0513e9362b541a31ed2d64292|
|56|ac307b8e1e417a272a4e3b9466fa682eae2255806a10837e6e845638af5366d4|
|66|980703214e5a180a855d9b43d82233c14f15796f784905ed884dc6dbb5736ac2|
|67|f30405e238f0f632f13a03b8d4f24f10a15dc96ceef96342d68b8929ef2156b3|
|68|328bded62b30351aae0bd0fea8a4ef2a66591eb89de0ec38f55ad82a5ac0a65d|
|69|e6ca40c18ceb1da2f804ff3a9837465c1bb075013d47b4046e364c1fef66be2f|
|70|c762bb7fd2ee0aa5c34df7e0d2aa5847cdcefc43dd5c9844ee05785b3bd46835|
|71|5e0a9b26134f3342c473e28100d9d9a160c57900959103e4781c15e12d9c85e1|
|72|0187b87b38e9a3f79f70a272583ab3e70fef63d5cd0d33bb4631c363df5aa267|
|76|0f94a1308ddf23a88c683bbbdb6d7bb0dc07fd1a3bdc1c80d51dc66218a10291|
|77|85bdf757caadec57c46b8783f9c235d1d53e34a3624762090dc7b52cb6c1c3f2|
|78|95f69ffc2db0f316ef83c5bf5fb5d69cf39360d5e4d9416792a3463b94ac09ef|
|79|309beb2a7ca3421c71bb265c23068a08c0f061486ec0cf3cd080b2f75640603b|
|80|f579f46d822c319b6ee31a3a362b84d231604586adec4fff34d3e45ccc0e9065|
|101|1dec6703ae95d40a5794dda8ffb6ff5526e9ee62bf4180d1631499f65c5ccb41|
|102|1143b0951726ddff050844b796daf6727a47cd777763c73e55573a2bd100edef|

Cumulative SystemManagement transfer preparation: 24 distinct archives, 181 verified PNG entries, 97 actual page views / 96 distinct source-page pairs (EN p47 repeat). Prior Base V2.0 inventory/details p103–105 not duplicated here.

## Architecture scope and strongest counterexample
- p67 actual §5.2 Das Konzept des Systemstarts describes a system in which functionally equivalent services can be provided by different devices when needed, requiring central control/configuration. German boxed Best Practice note permits omission of SystemManagementService AND SystemDocumentationService where service-to-device assignment is static and never changes during operation. English equivalent is visibly boxed on p68 immediately before §5.2.1. This is a material explicit exception to any unconditional system-wide minimum-one claim. Do not equate omission with provider implementation of all operations being optional once the service is present.
- pp68–69 actual §5.2.1.1 DE/EN exactly-one DMS on every device, exactly-one SDS and SystemManagement on one device each after completed startup of automatically started base services, no further instance. Context: centrally managed architecture just described; not universally every IBIS-IP system, not a per-device SystemManagement minimum. Do not extrapolate to transient/off states.
- pp101–102 actual §7.3 Dienst SystemManagementService, EN counterpart on p102: start configured services, monitor all devices/services, publish all their states. Automatic start on configured host. Maximum one SystemManagement instance, connects to only one IBIS-IP version of SDS, parallel management instances prohibited even across versions. This maximum is distinct from architecture-dependent minimum. HTTP service. Broken chapter references preserved in existing DR3012V20-005 context, no new ID.
- pp69–72 §§5.2.1.2, 5.2.1.3.1–4, 5.2.2.1–2: DNS-SD publication incl name/version/protocol/host/port/path, central management requests SDS configuration, queries available DMSs, maps identity to addresses, stores missing device/service error state and invokes DMS StartService for configured further services. These are SystemManagement CLIENT duties on DMS/SDS, not independent SystemManagement provider endpoint duties.
- pp76–77 §5.3.1.3 and §5.3.2.1–3; p79 English continuation; p78 actual Abbildung 5 and p80 Figure 6, example startup. DMS.GetDeviceStatus/GetServiceStatus are invoked by management; sample service Y uses SMS/SubscribeServiceStatus and SMS/ServiceStatusResponse. Here SMS explicitly means historical SystemManagement, not SystemMonitoring. Example establishes direction and named family but not independent mandatory support of all six endpoint operations, client duty, specific callback root, ACK or interval.

## General conventions and authority boundary
- p52 §4.1.3 Get/Subscribe/Unsubscribe (both languages): Get implies Subscribe and/or Unsubscribe wording; each Subscribe requires counterpart Unsubscribe and Get, and vice versa for Unsubscribe. Preserve direct-clause and closure logic as existing shared model; no unconditional family existence baseline, no pooling across provider/profile/family/role, no invented roots. §4.1.4 pp52–53 bodyless current-data Get vs parameterized Retrieve; §4.1.5 p53 state-changing Activate/Deactivate, separate safety context. 
- pp54–55 §4.3.1 defines five service states including starting; specifically status individually requested from DMS and periodically requested by SystemManagement. The latter is not a request TO SystemManagement. Base V2.0 documents starting in both languages and exact separate Enum V2.0 contains it (previously verified); selected V1.0 still excludes it. No new XML case or promotion of candidate.
- pp55–56 §4.3.2 network error handling vs XML error response vs field ErrorCode; wrong-address HTTP 404 not proof of unsupported operation, no specific unsupported operation representation or callback ACK established. p56 §4.4 DE response choice and naming context; p66 actual English technical identification continuation, different service versions use distinct ports or paths; no override of special SystemManagement max-one rule.
- The V2.0 static-assignment exception is directly verified now. V2.1 previous DMS report indicates parallel exception on p69; verify its own actual original independently. Earlier V1.0 EN/DE exactly-one statements previously verified, but their immediately preceding scope and any analogous omission exception must also be checked before declaring original-edition boundary. Do not retroject later permission automatically.

Next: pinned Base V2.1 original pp53–58,68–74,77–81,114–115 (navigation targets, actual visible locators control). Then revisit original EN/DE system-start introduction pages as needed to establish exception boundary. Complete six operation duties and two conditional families separately; then independent module/catalog/shared model. Counts unchanged 10/39,223/189/161/62,47 groups,192 IDs,0 automatic probes. No XSD, aliases, runtime, catalog, finding changes; no new XML tests. Full gates and ai-mem after accepted milestone.

Evidence transcription correction: the initial report commit a9d23175ab0f34b51098365e37df58e81aa9b66e contained a one-character typo in the p77 PNG SHA256 row. Rechecked against the verified archive render_manifest.json and corrected above. Source image, archive, actual visual assessment, counts and classification unchanged. V2.1 renderer already requested on that parent; no duplicate run needed.
