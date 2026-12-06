# Phase C — SystemDocumentationService V1.0: independent Base V2.0 comparison

2026-12-06. PHASE-C-SDS-V10-TRANSFER-21. Parent 0aa7ea830d0ba76d9a430cc4a38295ae10ea67a5; renderer 47703080155 and handoff 47703080208 SUCCESS on exact parent.

## Original page verification

Artifact 16008844948, 959005 bytes, locally computed SHA256 df40e238cd3c0029c4110045ec422e4c53052a89f55faf00166a1bf3eb0338a2 matches metadata; ZIP CRC clean. Manifest VDV301-2_BASE_V2.0, official URL https://www.vdv.de/301-2-sds-v-2-0.pdfx, SHA256 fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 /2374295 bytes, canonical pin run 33752224704, 115 physical pages. All five PNGs independently matched size, hash and dimensions 1323x1871, fully decoded and individually visually inspected from fresh exact archive entries. Printed/physical pages agree. Raw PDF not locally rehashed.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|98|239657|5d45c5901ef5452868f48c7734b21a6302c568f4e0a313d6e28541a9e7be59cf|
|99|188959|c10cadb37413df912f7e73b5d24af62838e6f310d4627950b4583309b21facf0|
|100|228465|b58764ce9790beca4d615a8ba225bd4baa6de19e88382a756c9d0df0e1c1437b|
|101|218281|1dec6703ae95d40a5794dda8ffb6ff5526e9ee62bf4180d1631499f65c5ccb41|
|102|180286|1143b0951726ddff050844b796daf6727a47cd777763c73e55573a2bd100edef|

SDS-specific cumulative three distinct archives, thirteen distinct PNG entries and source pages, seventeen archive-backed visual page views (four repeated EN pages). Earlier unrelated SystemManagement reviews not counted as new SDS inspections.

## Independently verified later schema route

Actual working and official VDVde/VDV301 tag VDV-301-2.0 file contents and Git blob identities match for all three files:
- IBIS-IP_SystemDocumentationService_V2.0.xsd ab959dddbfa2b8ca420af1b079501f94cff38051
- IBIS-IP_common_V2.0.xsd 8608e3dcd665c197c34da7f6ec6af5a3758da164
- IBIS-IP_Enumerations_V2.0.xsd 27e3c183b00381d959622d13c10543123af8eef6

Actual service includes Common and Enum V2.0, seven named complex types and five globals/five local group members. Actual Common IBIS-IP.int and IBIS-IP.duration both complex wrappers with mandatory Value of respective primitive type and optional ErrorCode. No replacement of historical V1.0 closure, no inferred roots for generic response or subscription structures, no new XML-instance test. V2.0 is a distinct later profile; evidence is comparative, not transferred duty.

## Actual Base V2.0 body

p98 §7.2 bilingual introduction (after DMS Stop/Restart sections): correct service heading, but prose in both languages spells SystemDocumenationService; existing DR3012V20-004 retained. Main tasks: document system messages and make configuration available; HTTP service and configured automatic start. p101 §7.3 begins SystemManagement; p102 explicit one SystemManagement and connection to only one IBIS-IP version of SDS, restriction on Management parallel instances not an independent universal prohibition on all SDS instances. Static assignment exception and precise presence scopes already reviewed in earlier SystemManagement evidence, independent SDS startup/role review still required.

p99 §7.2.1 Table28 six unmarked rows; identical names and request/response types to historical EN Table102 and DE Table23. Details:
|Operation|Actual locator|
|---|---|
|GetSystemConfiguration|pp99–100 §7.2.2 Tables29–30|
|SubscribeSystemConfiguration|p100 §7.2.3|
|UnsubscribeSystemConfiguration|p100 §7.2.4|
|StoreSystemConfiguration|p100 §7.2.5 Table31|
|StoreLogMessages|pp100–101 §7.2.6 Table32, §7.2.6.2 p101|
|RetrieveLogMessages|p101 §7.2.7 Tables33–35|

Get explicitly bodyless, response Choice SystemConfiguration or OperationErrorMessage. Table30 required TimeStamp, ServiceStartList and DeviceSpecificationList; literal broken Word references for both lists retained, no invented section target. Optional HertbeatIntervall xs:duration, described as interval for cyclic SystemManagement request, not subscription heartbeat. Table31 required lists, no TimeStamp, same optional PDF spelling/type. V2.0 actual XSD HeartbeatInterval IBIS-IP.duration both structures, distinct from V1.0 HeartbeatIntervall double/duration. Preserve established DR3012-003 and related DR3012V20-003 no double reporting; note PDF primitive xs:duration vs actual complex wrapper separately as literal notation observation, no new ID or compatibility behavior.

§§7.2.3/4 cite VDV301-2-1, no explicit edition in these clauses. Both Store responses explicitly DataAcceptedResponseStructure in Table28, detail §§7.2.5.2/7.2.6.2 general information-transfer response reference; immediate acknowledgement, not callback. Table32 LogMessage and DataVersion each 0:*; no nonempty restriction established. Table33 InformationType mandatory and NumberOfEntries mandatory xs:int; latter differs from actual selected V2.0 IBIS-IP.int wrapper and matches historical EN p89 Table107 (DE p66 Table28 correct wrapper). Thus candidate persists into Base V2.0, not EN V1.0-only. Table34 exclusive LogMessageData or OperationErrorMessage; Table35 actual LogMessageData header and caption correct, TimeStamp 1:1, Message 1:*. DE V1.0 Table30 copy-label error absent in EN V1.0 and Base V2.0 checked bodies; do not infer universal first correction or final version boundary before V2.1. No new identities, aliases, XML tests, runtime matchers, retention/count range rules, universal duties or callback root/ACK/timing.

## Next

Request Base V2.1 pp111–118, source pin 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a /2671005 bytes, includes service introduction, full inventory/details and history comparison p118; extra surrounding pages to establish exact boundaries. Verify exact renderer/archive/PNG bytes and visible pages; independently check official tag VDV-301-2.1 exact SDS V2.0 dependency closure. Then Common bodies and historical startup/general convention role evidence. Six rows still staged only in evidence; one documented SystemConfiguration family, no normative classifications yet. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes or new XML instance execution. Full gates and terminal handoff/ai-mem only after transfer.
