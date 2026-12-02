# Phase C — DMS V2.4 obligation review preparation

Date 2026-12-02. Parent terminal HEAD 575c72b32e71285e8276851f4487d2939a5017fa. Inventory closure final schema 46847213530 and handoff 46847213532 SUCCESS; final artifact 15587396622 SHA256 d250ba66cd19c358de7441af130e256bfc8261e4ecbdf6dce9f8b1985b0f9091 independently verified, CRC clean, 26 status and 26 CSV rows all exit 0, 5376 OK, 103 negative controls. ai-mem PR #608 verified merged 295f30d13ef57913b3b1fb11329ea53e2a4dc10d, F-20261202-322. This is a preparatory evidence commit, not normative closure.

## Applicable V2.4 general conventions
Registered source VDV301-2_GC_V2.4, VDV 301-2 01/2023, https://www.vdv.de/301-2-sde-v2.4-common-conventions.pdfx. Raw archived PDF pdfs/VDV301-2_GC_V2.4.pdf from previously verified artifact 9892036202, independently reopened and rehashed to 048f805fe3ddc894556899a94e36ec1b5d93eea31b8cdc5a88fac5ad87235e4d, 1767094 bytes, 84 pages, matching registered pin. PyMuPDF render 1.6 scale RGB, no alpha. Visually inspected actual printed pages 12,16,39,44,46,48,52,53,54,59,64. Individual PNG hashes (composites used for visual review; p52 individually):
- p12 7d8342960586d939a2fda25dbe9432879302ba6274dc0cfece2adb6f125fadba
- p16 51a3c500ee3ad6d0c0b568a70484da5203356df0eef78283aed7d135b5572590
- p39 de4c755befbe91a79c76ad384df92a243e77cd6e405fc91001f897403b82b2dd
- p44 3b95593ac27ae95cf27a373fc7deb9feb440d67358ad2d6c8601a395781b93ea
- p46 5f32c68134833774e76c97c8da58e54ed6fd1c4982935b949a876d20c5bc8654
- p48 89d8ce36fea5c21b3b24ec77b229304b035e015dfb485f88e830183397dea695
- p52 4ef1bf087d2ca1b3990d9a051287bd26980ccf9a4f75aa9b5d5b3ef27262df4d
- p53 5b1cf200e8226b8017b28fd03fe1762239af1df9c21d2d5d2c8b0b2f3c11f315
- p54 ec289e4334709f2fe87ef3739187e9fdd08dca68eecb4bdafbd21eb88a68b247
- p59 aaafc4ec7f0b5049030dbf5a34bd2840968d89394fe97eddd612485aeaa09713
- p64 9b865f30824807cd685d4cb2f17c22d51d07eb6e0836d75db355bb3385451796

Observations, not yet terminal row obligations:
- pp12/16 §1.1 Anforderungen an Geräte in IBIS-IP / Requirements on Devices in IBIS-IP: mandatory DMS provision, optional manufacturer-specific maintenance interface, optional reporting of subdevice state/information. Subdevices do not perform IBIS-IP services or participate in IBIS-IP communication. Presence of attached hardware does not prove reporting enabled.
- pp39/48 §4.1.1 Verwendung von HTTP-POST und HTTP-GET / Use of HTTP-POST and HTTP-GET: method depends on data passed to service. Do not equate bodyless invocation with safe invocation. Explicitly consider optional update fields and empty but typed InstallUpdate request, do not infer method from absent individual members. Separate HTTP operation calls from file transfer protocol.
- p44 §4.1.3 Konvention zu Get/Subscribe/Unsubscribe, pp52–53 §4.1.3 Conventions for Get/Subscribe/Unsubscribe: same-data relationships and optional monitoring, absence/zero Heartbeat means monitoring not offered. No universal heartbeat support. Apply to exact data families, not GetUpdateHistory or GetDeviceConfiguration by invented peers.
- p46 end of §4.3.1, p54 end of §4.3.1: service status can be individually requested from the corresponding DMS. pp46/54 §4.3.2 separates network/HTTP errors, invalid request XML, and missing/faulty data. HTTP 404 alone cannot prove unsupported capability. Need complete §4.4 response conventions pp46–47/54–55 and context-specific Common V2.4 comparison.
- pp59/64 visible startup example and §5.2.1 Start der Dienste / Start of the Services: one DMS per device, discovery of DMS and example GetDeviceInformation call. Derived core capability assessment requires combined service purpose/context, not a literal universal client invocation mandate.
- More navigation targets found by raw text only (no visual credit yet): pp32/38 configuration URL example, pp40/49 GetDeviceStatus example, pp45/53 differentiation Get/Retrieve, pp58/63 startup context. Visually verify before final row locators. Inspect SMS V2.2 applicability separately, no presumed version upgrade.

## Common V2.4 and exact selected candidate
Registered COMMON_V2.4 source https://www.vdv.de/301-2-1-sde-v2-4-commonstructure-enums.pdfx, SHA256 01c233239d6d488dd814e3c9fc2a21841913298ef25442a21ab9208c4120452a, 1689647 bytes, 63 pages reported by live viewer. Prior run 33658306978 returns no artifacts; direct screenshots of pp13/20 failed. Mandatory pinned renderer request now committed, pages 3,6,11-14,20,35-36,38,42,52,54-55. Live text navigation indicates SubscribeRequest/Response pp35–36, Unsubscribe pp38, ErrorCodeEnumeration p42; not final body locators. Full visual examination pending.

Exact selected Common V2.4 blob 1946fd37e29ced605654f49ea3d98cd2fbbdc8e4, Enumerations V2.4 2afed8cf23afa91db92b0f043cc5b4ad428b0f25 as recorded in verified inventory. Independently fetched exact source: SubscribeRequestStructure and UnsubscribeRequestStructure sequence Client-IP-Address required, ReplyPort/ReplyPath optional. SubscribeResponseStructure sequence Active, Heartbeat, OperationErrorMessage all optional; UnsubscribeResponseStructure sequence Active required, OperationErrorMessage optional. DataAcceptedResponseStructure choice of DataAcceptedResponseData or OperationErrorMessage; IBIS-IP.string Value required, ErrorCode optional. Eight ErrorCodeEnumeration values including OperationNotSupported. Static XSD observations only; verify original Common publication and exact response contexts before deciding unsupported semantics. No new XML instance tests. No universal response rule or normative duty from enum alone.

## Next
Verify pinned Common artifact and visually inspect exact pages. Complete GC visible sources and relevant SMS/architecture applicability. Independently review DMS original update lifecycle incl. missing URI and required later metadata, distinguish provider vs controller and conditional obligations from endpoint capability. Do not silently fill missing identifiers/timestamps or propagate V2.2 rules. No matrix/schema/checker changes, no new operations reviewed, 194/126/117/77 counters unchanged; zero probes; no XSD changes.
