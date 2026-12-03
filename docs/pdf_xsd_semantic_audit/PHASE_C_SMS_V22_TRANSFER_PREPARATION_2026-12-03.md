# Phase C — SMS V2.2 independent transfer preparation

Date 2026-12-03. PHASE-C-SMS-V22-TRANSFER-14. Parent a6d65f4147d3fadfd9134f883e9a1946d5dc2b56, final schema 47035396072 and depth-2 handoff 47035396063 SUCCESS. Final archive 15684648336 locally verified 98315 bytes, SHA256 372279db4ebc363fcc7e1bdbab6d2aad11f97aecfdc6091a3fb45e91a99fc045, CRC PASS, 26 CSV and 26 status exit codes 0, 6870 OK lines including 109 rejected negative controls, 154 expressions / 6884 evaluated evidence combinations. ai-mem PR #651 merged 459ddb3e177cb90e52ab14b9d268b5e83c8f42c0, readback F-20261203-324. Cleanup #652. DMS remains unchanged, 194 rows / 160 reviewed / 150 terminal / 44 unresolved; historical 192/192.

## Exact selected schema authority

Refetched selected files on exact parent and official VDVde/VDV301 tag VDV-301-2.2 tree f283697124750d12189b960b302b399769bad530. All three Git blob identities match:
- IBIS-IP_SystemMonitoringService_V2.2.xsd d8d3011965fcf7c5c15ecd6f0d7e917a3f9e6d3c
- IBIS-IP_common_V2.2.xsd 468fee6d177e7185dbcd5d3f90cfb114e29e01ae
- IBIS-IP_Enumerations_V2.2.xsd 2a23b512379b18e8f122ac1272cef8229fb86283

Actual SMS includes both dependencies; SystemMonitoringServiceGroup has only two response elements, both declared globally with same respective type. Common supplies four generic global root/type pairs. Exact Common SubscribeRequest/UnsubscribeRequest require Client-IP-Address, optional ReplyPort/ReplyPath. SubscribeResponse sequence Active/Heartbeat/OperationErrorMessage all optional; UnsubscribeResponse sequence Active required, OperationErrorMessage optional. Do not infer request/response transport endpoint from generic XML root. Existing SMS-001/002 and Common findings unchanged.

## Independent visible original inventory

Reopened locally retained EV-146 artifact 9987318510 (run 34026822637), 994106 bytes, SHA256 181ff01b16dae43ec2826299e6f14717aef1668d66491b6051ae07661ee607f6, CRC PASS. ev146_results.json authority matches registered SMS_V2.2 pin 996f639a81cb91ad20a8e78b6213e7c85d41ff0ec42caba4208d6c4652b140f4, 847416 bytes. Four original PNGs independently rehashed, size matched, decoded and visually inspected:
| Printed page | PNG SHA256 | Bytes |
| --- | --- | ---: |
| 9 | 6f813ae55fd3acc28e99f055978c504b9759e03b1cfb52a133adaf696a2f3b79 | 166033 |
| 10 | 97bf0974fa9a1ef98fed84d6c7c844afa804a7091d29061affbe5359205cc563 | 289934 |
| 11 | 02b26dddd0fa57785ee5e35757a03dc6f1b1a595ae006cdb5ffe66481b4a2b7f | 120616 |
| 12 | 41515d4afc0455e0628128f47eecba3d88364858882c5551b2616af72528addf | 114166 |

p9 actual §2.1 Operationen SystemMonitoringService, Table 1, exact six operations. No explicit optional marker visible. Absence of marker is not evidence that every operation is mandatory.
| Operation | Literal request type in Table 1 | Literal immediate response type |
| --- | --- | --- |
| GetDeviceStatus | none | SystemMonitoringService.GetDeviceStatusResponseStructure |
| SubscribeDeviceStatus | SubscribeRequestStructure | SubscribeResponseStructure |
| UnsubscribeDeviceStatus | UnsubscribeRequestStructure | UnsubscribeResponseStructure |
| GetServiceStatus | none | SystemMonitoringService.GetServiceStatusResponseStructure |
| SubscribeServiceStatus | SubscribeRequestStructure | SubscribeResponseStructure |
| UnsubscribeServiceStatus | UnsubscribeRequestStructure | UnsubscribeResponseStructure |

p9 §2.2.1 no GetDeviceStatus request structure; p10 §2.2.2 Tables 2/3 exclusive data or OperationErrorMessage, data contains mandatory TimeStamp and DeviceSpecificationWithStateList. p10 §2.3/2.4 refer to 301-2-1 subscription/termination structures. p10 literal §2.5 wrong GetSystemStatus heading, §2.5.1 uses correct GetServiceStatus and no request structure; §2.5.2 Table 4 choice data or error, p11 continued Table 5 required TimeStamp and ServiceIdentificationWithStateList. Device wording in ServiceStatus prose not a second schema semantic. p11 literal §2.6/2.7 wrong SubscribeSystemStatus/UnsubscribeSystemStatus headings, both explicitly delegate structures to Common. Preserve SMS-002 and DRSMS22-002, no aliases. p9 last pair missing Req./Resp. labels, types present (DRSMS22-004). p12 §3.1.1 extraction from former system-management context; earlier SystemManagementService and SystemDocumentationService no longer required for configuration; wrong 302-2 reference and misspelling preserved historical findings. No inheritance of DMS support classifications.

## Remaining original context and transfer

This is preliminary independently verified six-name inventory and structural authority, not a new active manifest or final SMS support review. Historical PNG archive does not contain raw PDF; no new local raw PDF SHA check. Need service identity and purpose/presence p3/4/8 and exact V2.2 GC/Common for transport and subscription roles, callback payload/ACK, unsupported response context. Existing workflow requests pinned SMS pages 3,4,8 at this HEAD. Verify returned artifact before use; no assumed semantics from DMS or generic HTTP behavior. Then design shared versioned envelope with explicit service specialization, lossless DMS regression and one active authority. No change to existing matrix/schema/validator, XSDs, or findings; no new XML tests or probes. No normative classification yet. CURRENT_STATE gate_pending; exact depth-2 handoff and render required, full gate before substantive closure.
