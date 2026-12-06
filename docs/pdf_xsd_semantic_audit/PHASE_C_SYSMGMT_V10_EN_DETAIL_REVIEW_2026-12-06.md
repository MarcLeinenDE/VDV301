# Phase C — SystemManagementService V1.0: EN 2014 detail and historical terminology

2026-12-06. PHASE-C-SYSMGMT-V10-TRANSFER-20. Exact parent 6bf9deb7a88624e5826bfa6bf7a2417338f7211d, handoff 47646349241 SUCCESS, pinned EN render 47646349247 SUCCESS. Intermediate evidence checkpoint.

## Source and release authority

New EN archive 15985319739, 441362 bytes, SHA256 056c395b402f2a5f1b65246cfe17e91273a9ac8de5d55a09b2acfb08e0cf7606 independently matches GitHub metadata, CRC PASS. Exact VDV301-2_V1.0_EN pin e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 / 2403598 bytes / 135 physical pages. Both PNGs 1323x1871, size/hash/decode verified, actually visually read. Page91 269589 bytes SHA256 5dad76930429c141c66a00d7d2b22d8019e16317f9b0b645f7c99fb815fa68dc matches earlier DR3012-005 verified render exactly. Page92 217236 bytes SHA256 a78ef4241a53ac5818d655d9d694f6466fa4d612b384ceac7487f467e523c4fe, next TicketingService context, no additional SystemManagement operations. Raw EN PDF not locally rehashed; pinned renderer checks original bytes.

Rechecked exact official VDV-301-2.1 Common V1.0 blob 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c and Enumerations V1.0 blob a9bea5bc73003ed91ded8519db06c32c4067831d. They equal the 1.0/2.0 tag and selected branch blobs already checked. Historical 1.0 aggregate vs later 2.0/2.1 standalone authority remains distinct.

## Complete EN visible detail body

| Canonical documented operation | Actual visible 2014 EN heading / table |
| --- | --- |
| GetDeviceStatus | p90 §9.10.2 Data Structure of Operation GetDeviceStatus; §9.10.2.1 Request; §9.10.2.2 Response, Tables111–112 |
| SubscribeDeviceStatus | p90 §9.10.3 Data Structure of Operation SubscribeDeviceStatus, references §§10.51/10.52 |
| UnsubscribeDeviceStatus | p91 §9.10.4 Data Structure of Operation UnsubscribeDeviceStatus, references §§10.57/10.58 |
| GetServiceStatus | p91 literal §9.10.5 Data Structure of Operation GetSystemStatus; §9.10.5.1 Request; §9.10.5.2 Response, Tables113–114 actual response identifiers GetServiceStatus |
| SubscribeServiceStatus | p91 literal §9.10.6 Data Structure of Operation SubscribeSystemStatus; references §§10.51/10.52 |
| UnsubscribeServiceStatus | p91 literal §9.10.7 Data Structure of Operation UnsubscribeSystemStatus; references §§10.57/10.58 |

Preserve literal contradictory headings in locators, not aliases. Actual inventory p89–90 Table110 names ServiceStatus throughout. Existing DR3012-005 precisely covers this same historical terminology mismatch in EN/DE V1.0 and Base2.0/2.1. Registry/source locators and prior boundary report freshly checked. DR3011-002 conceptual Part1 example is independent, its Part2 inventory control remains correct; do not extend its scope based on a separate detail-heading issue. SMS-002 successor identity remains independent. No new finding or scope change. EN Table113/114 description uses device-state wording for services; candidate historical wording observation, do not automatically extend DRSMS22-002 to another service/version. Compare later originals and existing IDs before adjudication. Last pair missing Req./Resp. labels in table remains separate from operation identity. Actual GetServiceStatus response required exclusive choice of fully qualified GetServiceStatusResponseData and OperationErrorMessage; payload TimeStamp and ServiceIdentificationWithStateList 1:1, §10.39 referenced. GetDeviceStatus similarly references §10.18. Original Common structure body review outstanding.

## Architecture evidence

Existing EN archive 15421165680, run 46505659996, previously recorded SHA256 80650b44fa62e6ee950a15a72571a9c99f662d1ae13402c472ba7a0ee2eda1fb independently rehashed from existing local file, CRC clean; all 25 PNG sizes, hashes, dimensions and decode checked against exact pin. Freshly visibly read p47 SHA256 9b59b6171fd1a7a2e470b6cbdbffafb40497c29580bd5b178586bcb2b03948bf, §7.3.2.1 invokes service-start operation at DMS, §7.3.2.3 periodically queries all DMS for device/service status; example Service Y subscribes to SystemManagementService to obtain system-state changes. These are upstream management-client actions and example downstream subscription, not proof of every provider-side Get/Subscribe/Unsubscribe duty. Review rest of startup example and architecture from actual pages. Distinguish EN exact singleton (operating system) from DE later wording and later SMS no-longer-required architecture; no retroactive duty change.

Total this cycle nine render archives (seven previous, new EN, reused startup), 62 verified PNG entries and 13 visible page views (10 previous + 2 new + p47). Prior report accurately describes initial checkpoint. No new executable instance tests, full gate, canonical catalog, findings, XSD or memory change.

## Next
Request DE V1.0 pp44–49,66,68–70 from pinned original, read actual details and startup/monitoring. Reuse earlier DE p67 and general convention evidence. Later Base2.0/2.1 detailed pages: prior DR3012-005 boundary archive 11664756069 run38038078632 for pp103–104 and 11665100674 run38038111823 for pp116–117, reverify exact artifacts if available; missing pages use pinned renderer. The prior boundary report lists exact historical PDF pages/actual headings; no locator inference. Check selected Common V1.0 and original EN embedded structures (actual refs 10.18/10.39, dependent identity/state/service types and generic Subscribe/Unsubscribe, enum exact); retrieve missing render pages. Assess service presence in operating legacy system and individual duty separately. Do not copy later SMS obligations or root availability. Two documented conditional groups. Current counts unchanged 10/39,223/189/161/62,47 groups,192 IDs,0 automatic probes.
