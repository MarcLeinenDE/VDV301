# Phase C — SystemDocumentationService V1.0: independent historical EN architecture and operation-role review

2026-12-07. PHASE-C-SDS-V10-TRANSFER-21. Parent 5b1ea9524879271bd0038e234a61552f7b31e8b3; renderer 47728440139 and handoff 47728440114 SUCCESS on exact parent.

## Independent original evidence

Artifact 16020366830, 4402128 bytes, independently computed SHA256 d54cafa44563ce47933adcc4e555a0cc8084ec4d122a6c5a98948e2822dd238d matches GitHub metadata; ZIP CRC clean. Manifest VDV301-2_V1.0_EN, official URL https://www.vdv.de/301-2ses.pdfx, SHA256 e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 /2403598 bytes matches actual canonical pin, evidence run 37895410420, 135 physical pages. All 19 requested PNG entries independently matched SHA256, size and dimensions 1323x1871 and fully decoded. Actual all 19 pages visually read via lossless paired images and single p63; printed and physical numbers agree. Raw PDF not locally rehashed.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|31|236012|a14a6dcbfccfc781b36d5325a2d618efbc4a2c96664504c937d368a2f9a0a9fa|
|32|216817|a5a704d2a947796ce9607dfbf132a2cdc89ee81b90be286a039ca41daa24425a|
|33|198414|60da0f08f4fc4f35a5cee230cf1a18af76be04ead002fa2a9ed241fac4f02d7e|
|34|235153|b9ac90d10219686e9015d87bf2bb5f79d96866c7b325310fc91cddc3b58a8fae|
|35|218766|4121299ec38b9aa4c72525376eebd4a77e235bf25c9d466a11559e69b2a03dd9|
|36|256962|ec7c539a2aa1bce2be6dfb53371f21ce7cb1be4be4b8e64736d73b33bcf24361|
|37|277704|9540b382af20b1b1f0e28918819b586840aba571e133370002a1dcae909a605d|
|38|244875|5438aedd4737b35846edf30b39c129499103de94ad9cb243edcdef7242951f59|
|40|332782|e5781e8949ce93468f36ca3790014e5f027e82ad320f480b3c9cac2eb9b12871|
|41|242497|069a2cefe95899dafb4708fd82c1c7a075175e5b57f58d6f5b179fa98fda88fd|
|42|247853|ab06ccb1a21ae592d0aa0ca26309cd90d71699333ff89e22c81788d5e7ff9d5b|
|43|321326|3836aba64059398f8abb69979fd9ad51a6daa502a88cf30ceb29a17668eaedc9|
|44|297224|c9b4b616308e97958405a410de213a768ade53962992bb49e78c81e89ab0fbdc|
|45|255538|7d7e7a60ca6e9e9676a0fb2da948b4fac74361e76aa8d1ed926abdb01a4e8666|
|46|289956|55274f2dd6d4e535f51a4a9173cd7ce498aaf43d149de74b256732a1b02c57fb|
|47|214204|9b59b6171fd1a7a2e470b6cbdbffafb40497c29580bd5b178586bcb2b03948bf|
|48|238961|09eaf6bd129d26d717ed450b0e89c2f9755cbe2ccbbb002bbb92923506541dfc|
|62|240325|5b6562662aca46a49d1445949e53dcff1c16b0caa3af1855360aa22399388fb0|
|63|183031|5307fc23ded7f6a748dfa1e45a0266ce073ac8950ff4a3c2935b2cd20b8afa10|

SDS-specific cumulative eleven distinct archives, 111 verified PNG entries / distinct source-page pairs, 108 actual visual views (four repeated EN service pages), 104 distinct visually inspected source-page pairs. No new credit for earlier other-service inspections.

## Historical general conventions

- pp31–32 §6.1.1: HTTP POST when data supplied, GET when none; all Get operations GET. Combined with actual SDS Table102 and detail §§9.9.2–7, GetSystemConfiguration bodyless GET; Subscribe/Unsubscribe, both Store operations and parameterized RetrieveLogMessages POST. Method does not determine operational safety. Store and subscription lifecycle state-changing, explicit opt-in; Retrieve read-only but parameterized POST, no automatic probe.
- pp33–34 §§6.1.2.1.1–5 distinguish setting values, Get current data, subscription notification on change, Unsubscribe and parameterized Retrieve. p34 §6.1.2.1.5 expressly names RetrieveLogMessages in an illustrative example referring to the last ten required in IBIS. This is not a universal SDS obligation to retain/return exactly ten or a selected-XSD count constraint. Same paragraph says without parameter a list of matching information is returned, but actual selected Retrieve request type requires InformationType and NumberOfEntries, so do not infer missing body/fields allowed. Preserve literal scope and check DE/later wording, no new finding identity.
- pp35–36 List and DMS control conventions, not SDS obligations. p36 §6.1.3 direct clauses: Get => Subscribe OR Unsubscribe; Subscribe => Get AND Unsubscribe; Unsubscribe => Get AND Subscribe. Actual one SystemConfiguration triplet only; conditional closure under independently established applicability per canonical shared model. No standalone group inferred from Retrieve/Store. p36 §6.1.4 distinguishes current bodyless Get from parameter-dependent Retrieve. No universal endpoint availability inferred from unmarked rows.
- pp37–38 §6.3.1 five service states, historical selected enum lacks starting, prior separate candidate. §6.3.2 separates network-layer error (wrong-address example HTTP404), XML free error text and wrapper ErrorCode for missing/faulty data. Not unique unsupported encoding. §6.4 conditional service-specific type naming and mandatory exclusive data/error response concept, not assertion of global roots. No generic callback ACK, timing or heartbeat inferred.

## Actual startup architecture and SDS-specific evidence

- p40 preceding §7.1.3 expressly assigns information about devices and required services/versions to SDS; §7.1.3 says client service dependencies implementation-defined, first matching discovery, not permission to omit central architecture. p41 continuation of §7.1.4 states functional identity exchanged especially at system start between SystemManagementService and SDS to determine system configuration and start correct services. Functional identity and technical address discovery distinct.
- pp42–43 §7.2 startup two stages, automatic base-service startup then centralized control. p43 §7.2.1.1 expressly requires after all devices and automatic base services have started exactly one SDS on exactly one device, no further SDS in described IBIS-IP system. Exactly one DMS per device, exactly one SystemManagement separately. Manufacturer/device-specific automatic-start configuration decides host, not universal permission to omit SDS. Corresponding EN historical intro does not contain later static-assignment exception; negative comparison scoped to checked body, not exhaustive absence elsewhere.
- p44 §7.2.1.3.1 System Configuration Request explicitly describes first SystemManagement client request of configuration from SDS and receipt of functional system description, before matching devices and issuing start commands. §§7.2.1.3.2–4 then query DMS, associate functional/technical identity and use SDS configuration for further service starts. p45 §7.2.2.1 calls DMS.StartService after configuration known; §7.2.2.3 recommends system-state knowledge to subscribers, not universal SDS subscription duty.
- pp46–47 §§7.3/7.3.1.1–3 explicitly example SDS on device B, SMS (historical SystemManagement) on A, automatic start and publication; p47 actual §7.3.1.3 names SDS/GetSystemConfiguration as concrete request by management when SDS appears in DNS-SD. p48 Figure4 illustrates that exact call to SDS before DMS status and service start. This is stronger SDS endpoint evidence than a generic purpose or an unmarked inventory. p44 is general architecture procedure, p47–48 concrete example corroboration. Candidate scoped provider duty for GetSystemConfiguration in described historical centrally managed startup, corresponding client role SystemManagement; NOT a final universal operation classification or proof of arbitrary manufacturer support. Evaluate exact DE and later Base clauses and canonical condition predicate expressibility before decision; do not copy previous SystemManagement all-unresolved conclusion automatically.
- p47 §7.3.2.3 periodic status queries target DMS, example Service Y subscribes to historical SystemManagement, NOT SDS. p48 Figure4 same; not independent evidence of SDS subscription availability. pp62–63 §§9.3/9.3.1 DMS introduction/operation inventory distinct (including device error messages); no SDS Store/Retrieve mandate there.
- Prior actual EN service body pp86–89 describes documentation of system/device status and initial configuration; both Store immediate DataAcceptedResponseStructure contracts are explicit, not callback ACK or independent mandatory support. No independent Store or Retrieve support minimum established by checked startup/role passages. No inferred retention/ordering/nonempty data or positive count constraint.

## Next bounded step

Request historical DE V1.0 pp29–36,39–49 (19 pages), source pin 2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75 /1790447 bytes, evidence run33752224704. Navigation targets actual general operation conventions and architecture/role startup, especially configuration request and named GetSystemConfiguration; compare literal Retrieve example and group clauses, then Base2.0/2.1 startup and static exception, independent operation duty classification. Prior SystemManagement report freshly read only for navigation and existing architecture boundary; new SDS-specific duty assessment required. Six operation rows remain evidence-only; no terminal classification or change to shared model yet. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes or new finding IDs, XML instance tests or live actions. Full gates and checked ai-mem milestone only after accepted transfer.
