# Phase C — VDS V2.0 exact authority and original-source preparation

2026-12-16; PHASE-C-VDS-V20-TRANSFER-44. d6e7dbf4ac065d31a6dfd32d4351344a91a2680a final TSM V2.2 schema49672513957/job153000143490 and independent depth-2 handoff49672514010/job153000143226 SUCCESS, actual logs; ZIP16942886701 actual114581 bytes SHA256 25267135ff0d1240740d4f034bbf28c86d1424f1899a0368134eceea115b29a2 matches API digest, CRC clean,56 entries, all27 CSV and27 status files0. DMS6870 OK/109 negatives, catalog1305 labelled negatives +7 documentary identity controls; 13584 ordinary+162 baseline fixtures+6 cross-edition,141 family/135 catalog negatives. ai-mem PR1220 merged 59411b1ff59ec5379e729db5fc32c3f39293368e F-20261216-001, self-review comment7753753251, exact three-file readback, cleanup issue1221 pending (no connector delete function).

## Exact executable authority

Six file/ref combinations re-fetched at exact work parent and official VDVde/VDV301 tag VDV-301-2.0; tag resolves to f2569a91f0a7c737a0ca7c0280b28ad223d7ee08. All three Git blob pairs equal and all three are in official class of sdk_manifest/root_schema_authority_v0.1.json.

| File | Exact Git blob |
|---|---|
|IBIS-IP_VideoDisplayService_V2.0.xsd|fcfdadd3b62a584370cae326004050b4dc832e23|
|IBIS-IP_common_V2.0.xsd|8608e3dcd665c197c34da7f6ec6af5a3758da164|
|IBIS-IP_Enumerations_V2.0.xsd|27e3c183b00381d959622d13c10543123af8eef6|

Service includes Common and Enum; Common includes Enum; Enum no includes. Five service globals and five identically named local group elements, no Common/Enum globals: ListViewCapabilitiesResponse, SetVideoViewRequest/Response, SetNextViewIndexResponse, GetDisplayStateResponse. Historical inventory reports document six operations including generic SubscribeDisplayState and UnsubscribeDisplayState; actual document inventory and role/transport/payload bindings must be independently read, not inferred from XSD count. No service-specific lifecycle roots, no new aliases. SetNextViewIndex has no global request root; do not infer safe read-only operation from absence of request data.

Exact structures: all five compositors are xs:choice. ListViewCapabilitiesResponse alternatives ViewID IBIS-IP.int, ViewName IBIS-IP.string, ViewType VideoViewEnumeration; SetVideoViewRequest ViewID or Timeout IBIS-IP.duration; SetVideoViewResponse and GetDisplayStateResponse State VideoDisplayStateEnumeration or CurrentViewID IBIS-IP.int or optional OperationErrorMessage IBIS-IP.string; SetNextViewIndexResponse State or optional OperationErrorMessage. State enum On/Off/InvalidViewID/InvalidOperation/NetworkError/NoSync; View enum Single/Dual/Quad/1plus5/1plus7/Nona/Black/Sequence. Structural validity is not semantic completeness or device capability. Do not repair or normalize.

## Historical identities and executable evidence

Reopened canonical finding_semantic_classification registry VDS-001–008, all eight exact SOURCE_LOCATOR_REVIEW reports dated 2026-11-29, and prior deep-read VDS_V2.0. VDS-001 V1.0 strict authority gap only, V2.0 compatibility statement not substitution permission; VDS-002 capability compositor, VDS-003 request compositor, VDS-004 three response compositors remain separate official V2.0-only executable mismatches. VDS-005 V1.0-only generated reference residue, V2.0 correction boundary. VDS-006 valid leading-minus choice notation, possible incomplete printed alternatives in four response tables per edition, documentary anomaly only; earlier deep-read heading "malformed printed cardinality" is superseded by canonical correction and locator review, not independent defect. VDS-007 cross-reference version-label error creates no V1.1 alias; VDS-008 RTP/SOA terminology only, no external protocol adoption or media checks inferred. No extrapolation from VLS/VRS. Current final archive EV-103 log independently read: 485 OK lines including VDS-002 35/35, VDS-003 40/40, VDS-004 125/125 and VLS-002 140/140 disproof, PASS. Existing test-only evidence, no production runtime matcher and no new local XML execution.

## Original PDF availability

Canonical source registry VDS_V2.0, VDV 301-2-13, DE/EN, https://www.vdv.de/301-2-13-sdes-v2-0-video-display-service.pdfx. Source pin33226181059 SHA256 c287df20d8225af2afcd37dfdb487eb4922b89ce78c287da91745d12b410c8a2,903444 bytes,20 pages according to exact render manifests. Three prior archive associations independently re-fetched from GitHub listings, actual ZIPs downloaded and SHA256/size/CRC checked against metadata; all nine PNGs individually SHA256/size/dimensions/PIL verify and full decode checked, exact source pin/size/page count.

| Run / archive | Pages | Actual ZIP SHA256 |
|---|---|---|
|46236823105 / 15300452299|1,4,11,12|15cb471cfda4edb9b2ec604d05487b0bfcd713d932cfd19b5a945be93a9ade78|
|46246080216 / 15304220277|13,14,15|47c491708f991b98d06bf0c17355e5a1cb07a84850813ef2711f2cf2be002329|
|46268624009 / 15313405701|6,10|4e40a476c5696b32a659d4676459f1d885d25c62697ac90828484ca17f73f21a|

Nine distinct pages technically verified only; no new visible-body review or original raw PDF rehash in this checkpoint. Request remaining 11 pages 2,3,5,7–9,16–20 using existing pinned-byte renderer request (no workflow modification). Before further work verify actual renderer and depth-2 handoff for exact new HEAD, source pin and all rendered PNGs; visually review all 20 pages including figures, deletion/choice markings, actual Table1 and operation body, startup/dependencies, external protocol scope and references. Then independently compare applicable Base/Common conventions and version dates; verify independent provider duties and family applicability without analogy. No new normative closure yet.

Accepted32/39,443/400/169/274,100 ordinary+4 separate families, historical192, supplemental17 incl4 documentary/0 implemented, zero automatic probes. No XSD, SDK, runtime, registry, workflow or dependency change; render request and evidence only. No automatic synchronization or background agent.
