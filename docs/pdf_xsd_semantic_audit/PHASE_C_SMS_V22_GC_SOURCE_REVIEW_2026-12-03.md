# Phase C — SMS V2.2 General Conventions source review

Date 2026-12-03. PHASE-C-SMS-V22-TRANSFER-14. Parent 7605a8a5b043197896efbc563d9ec4f93560ca42, exact HEAD render 47037406140 and depth-2 handoff 47037406331 SUCCESS. Intermediate original-source evidence, not normative matrix closure.

## Exact original and local verification

Re-downloaded artifact 15686278354 (5857047 bytes). Local SHA256 9ef7bd2802feadebbe0235e778e440162e4fb231b04b81545b28ebfb008ee126 equals GitHub digest; ZIP CRC PASS. render_manifest.json: VDV301-2_GC_V2.2, official URL https://www.vdv.de/301-2-sdes-v2-2-common-conventions.pdfx, SHA256 96cf4a146e0c7bfc12eb21a5701d73ed3c570d7689c9f738450cc783206af051, 1562305 bytes, 79 pages, source pin run 33752224704. Registry readback matches. Job 144016954235 exact original verification, independent navigation re-fetch/hash, upload SUCCESS; navigation log explicitly reports same verified SHA and page count. Raw PDF not included in ZIP: no independent new local raw-PDF hash; old raw archive 9892036202 unavailable as previously documented. All 33 PNG SHA256, byte sizes, dimensions 1324x1871 and PIL decoding independently verified against manifest, and all 33 visible original pages inspected as individual page or two-page composition. Manifest and page_navigation.json retained in archive. Actual visual page fingerprints (not TOC locators):

| Printed page | PNG SHA256 |
| --- | --- |
| 9 | 45ce078745631506c1e4fd89e4a1e20977b2f3444576c19f5bee05adbf26c3c0 |
| 13 | 010b01097bbb9be38fff083415e1e2f4f630b645c53cfd8a3a001d548fd7a9fb |
| 18 | 743ef9a542509d3ab5bad8146fc7a41d1d509d49ffd1c4d48b4c4a22be15ee40 |
| 19 | b42ff8d751c6a24dd9efa92f469494cc4f0481c316be0140ef060800457f6f90 |
| 20 | 1daa0a654816510463e8644cc48c94cb6802189fb4af68c6641066d178cbd46c |
| 21 | 928b302671a9eaa62b297e1e6fef26e877f7b24e0d276cdf611568b1895a7f9a |
| 22 | 582ea7b15d72070a8a7f63f1a58ecc0ba6497e18ac3a84b2244d34339ece4ef1 |
| 28 | 9ce89710ec86fad5336004f35ff2a2283e96da560085be5a0bbb4bd4460eb995 |
| 34 | bf6eb5bda23cd9768cbb4d1add02f343e789a74c63e4416c2536492c478717e7 |
| 35 | 47ec818d7399b44a5b5a1c2805a2f1a98a0384adf0551f96c0f0f510baacb819 |
| 36 | 65be4ed1daf2dd803a810f4cedb5c3b192b3418c7cddca20c0b2e665d938b431 |
| 37 | 702813888bf28605c91817265c4362aee42437fc640d5e1702f8bdf7b98e38db |
| 38 | c75bedd163eff81643303a7c835f2125871cd429542a4686ac9db2898c85f2b3 |
| 39 | b3d39a1ecd34ecb1d3018e746d115502347f2f4dabf7a509a787293a88c43481 |
| 40 | 821c834ea64257d02849b4bfbb02166adbea08a6468161749af03e221f6981dc |
| 41 | 42ade8864e558d4cf441f25234f95174283bb1a43ad9d6171d0f94563e5aadac |
| 42 | e4e673dee635da18c3b4507962f3d5e1d05b912d2cbe880c9a4c4197aefbd74f |
| 43 | 91d725de2d74a303d57952579b7dd5bcb26688d0aff40aa37cdac987f22eba95 |
| 44 | 93bed0d9bb8d6ef197e9b4ae782561c0386ab7c84ec7f494ab2b2a54c9760275 |
| 45 | 5bdf2be89d8d91d2b1dadad5e64556310d1fec56ecc37cb1f6f20dccf23b7fdc |
| 46 | 545c18d9f18e0c4100fc7d0a8c4bc2c939ed70ac778f8aaeb633dddc9f65b1c3 |
| 47 | 7a858868f8359055c11def1a6629dc26e503c10d08db65fa7fd65fb339c80368 |
| 48 | d5db3150acefed91e49a6c0e9a526a6ebe074d014c2c788362210df5a05eaa74 |
| 49 | 4b9c74a097cbea12cceea53112b520614239f9a4674cd232c8d18e3441ab78de |
| 50 | c593a9779662153b164f4e9dcbe190eca30cb43273c695f4f100f8fe728f3ae5 |
| 51 | 79f2b6ae099d87342cea48389f76eefff75d227c3154661a6824d590c957115b |
| 52 | bec2f761449aee163eb9fbce494cacbda3ddbcd3af8c7c1ebf2bad7db01096fc |
| 54 | 970078757bd010886f75591237377c2d44985a95717598c7693810623bea9aa3 |
| 55 | 152084cc51167e28fc0bd9fdfd1fb89f27200db2834814727455a5da27683b58 |
| 57 | dd2f0d18ab363134b36d97b95315a15c8d43b74832aad01af9ee23e3f0c5c900 |
| 59 | cf329443d6f62e5073d866fa783708c08b1306812d068cd11bfc4caabeecbe7a |
| 60 | 63b8b513c4d0196c1650d200e477d70d665c489b675680ac3282a85682f53305 |
| 70 | 7e620ddd9d380fa99f68e57ddb4bd084840dde20a7f90b653bc942ce155591a5 |

## Service scope and uniqueness

GC pp9/13 actual §1.1 mandates DMS per participating device, with optional subdevice reporting; no corresponding SMS minimum in these provisions. GC pp52/57 §5.1.1 limits a functionality to one active service, while multiple same-type services can serve distinct functionalities and have distinct addresses. Do not equate this general uniqueness rule with minimum deployment or override SMS-specific at-most-one per system (SMS p8 §1.1). GC pp54/59 §5.2 autonomous startup; pp55/60 §5.2.1 exactly one DMS per device, §5.2.2 DNS-SD publication. Startup example uses DMS/CIS; not an SMS requirement or an exhaustive startup trace. GC p70 §7.1.1 records removal of older SystemDocumentationService, removal of device/service activation/deactivation operations, simplified startup and separation/renaming SystemManagement -> SystemMonitoring. No proof of inherited mandatory minimum SMS. Live official PDF navigation found §3.2 at pp25/31; screenshot p31 visibly contains service catalog URL, p25 screenshot inaccessible. No byte pin verified for this web view, so supplementary corroboration only, not part of 33 pinned visual pages. Catalog listing is not a deployment obligation. Based on reviewed material, retain minimum SMS presence unresolved (not explicitly optional), maximum one explicitly documented; complete bilingual comparison before classification. Distinguish system deployment from provider capability if SMS is installed.

## Transport and exact operation contexts

GC pp18–19/21–22 §2.3.2 and §2.4 event-driven information transmitted using HTTP; reliability at protocol layer. p20 §§2.1–2.3 address/configuration context, project-specific parameters, no fixed endpoint inferred. p28/34 §3.5 DNS-SD HTTP SRV service/port/target/protocol, required TXT ver, optional path. Example is DMS configuration, not SMS root or address proof. pp35–36/44–45 §§4.1.1–4.1.1.2 operation call POST with supplied data, GET without data, all Get operations GET. Applies with SMS p9 Table1 and exact documented types: GetDeviceStatus/GetServiceStatus GET, no request payload; four Subscribe/Unsubscribe POST with generic request data. This is derived from specific operation inventory plus exact version conventions, not copied from DMS. No HTTP method implies permission to invoke. No fabricated SMS-qualified request XML roots.

GC pp37–39/46–47 §§4.1.2.1–4.1.2.1.4 differentiate current data, subscription registration, termination and specific retrieval. Subscription avoids redundant cyclic Get queries and informs subscriber on changes. pp40/48–49 §4.1.3 reciprocal same-data family support convention: confirmed Get implies Subscribe/Unsubscribe in same family; confirmed Subscribe implies Get/Unsubscribe, confirmed Unsubscribe implies Get/Subscribe. Retain two SMS families DeviceStatus vs ServiceStatus, no DMS-to-SMS peer, no inferred support from obligation itself; only explicit same-provider exact-profile evidence. General convention does not by itself prove either independent family initially supported. pp41/49 §4.1.4 current data vs Retrieve with supplied dataset. No Retrieve or List invented. Not a normative row classification yet.

## Notification and ACK limits

GC pp40–41/49 §4.1.3 subscription monitoring: provider may offer heartbeat, sets interval, reports it in SubscribeResponseStructure; absent or zero means no monitoring offered. With nonzero heartbeat, latest data is sent by interval expiry; receiver can detect fault and renew if needed. Project-specific interval, no universal fixed number. §4.1.2.1.2 pp38/46–47 establishes notification on data change. Common p32 Table56 optional Heartbeat and exact XSD previously reviewed. Preserve distinct registration response (SubscribeResponse), subsequent notification and any HTTP response to that notification. Reviewed SMS, GC and Common sources do not establish an exact SMS callback payload root/type, mandatory initial delivery, callback HTTP status or XML body/ACK binding. Generic DataAcceptedResponse exists, not proof of binding; no application-level ACK requirement inferred from transport reliability. A normal HTTP response to a callback is conceptually distinct from a required VDV XML acknowledgement. Keep unproven fields explicitly unresolved; don't interpret missing XML ACK as nonconformance. No new callback endpoint/path, role, root or status expectation inferred.

## Error and response boundaries

GC pp41–42/49–50 §4.3.1 service states/dependencies; individual service status retrievable from its local DMS, distinct from SMS aggregate. §4.3.2 pp42/50 transport failures, malformed request XML error information, missing/faulty data with syntactically valid error-marked payload are separate. HTTP404 example is wrong address, not normative unsupported encoding. §§4.4 pp42–43/50–51 general naming/choice convention; exact SMS two response choices and Common generic sequences still authoritative as previously verified. Do not apply generic choice rule to specific V2.2 subscribe/unsubscribe sequences or to unestablished callback ACK. Exact direct OperationErrorMessage/ErrorCode reporting OperationNotSupported is at most correlated report, not automated manufacturer verdict. Ordinary field errors, negative Active and transport errors not equivalent. Existing source discrepancies retained; no new historical finding ID or executable matcher.

## Next bounded step

Request remaining SMS V2.2 printed p7 German scope and p13 references through pinned workflow. p13 corroborates historical reference error SMS-004, not a new identity. No claim of visually reviewing those pages yet. Then finish independent inventory/model-transfer design; do not broaden DMS schema unchecked. Exact SMS/Common/Enum official blobs remain unchanged. No obligation matrix/schema/validator edits or new XML tests in this commit. DMS 194/160/150/44, historical 192/192, zero automatic/live probes, no manufacturer release. CURRENT_STATE gate_pending; new exact HEAD handoff and render required, full/final gates before terminal closure. No ai-mem update until milestone.
