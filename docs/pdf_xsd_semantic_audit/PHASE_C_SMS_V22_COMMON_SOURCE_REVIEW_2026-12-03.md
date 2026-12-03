# Phase C — SMS V2.2 identity and Common source review

Date 2026-12-03. PHASE-C-SMS-V22-TRANSFER-14. Parent 9b095eb3df733d5bf8796d5ac42bfc490b9879ed; handoff 47036651643 SUCCESS, pinned render 47036651701 SUCCESS exact HEAD. Intermediate evidence, not terminal SMS inventory/obligation closure.

## SMS original identity and purpose

Fresh render archive 15686880038, 330636 bytes, SHA256 557fd20fe2efe9845a97accfd4ad4d80df4098ff7f8a3eb223ddf1be984a5c55 matches GitHub metadata; ZIP CRC PASS. Manifest source SMS_V2.2, SHA256 996f639a81cb91ad20a8e78b6213e7c85d41ff0ec42caba4208d6c4652b140f4, 847416 bytes, 15 pages, pin run 33268541691. Exact source-check and independent navigation-check CI steps SUCCESS, job 144014420810. All three PNGs verified SHA256, size, dimensions 1324x1871 and PIL decoding, then visually inspected:

| Printed page | PNG SHA256 | Bytes |
| --- | --- | ---: |
| 3 | e6bff9bf9d9a8a2806c12d9185ec698721b09dd10521bf9fe7930f8d99527996 | 117619 |
| 4 | 21e83af779aaade3babb517d76399be40af77ca47bf25c9fafb7d3cbe15b1ab3 | 162559 |
| 8 | 16899d5b4a66b9be979f9b76a251a3be84639320bcfd43bf57e9f922af762ab9 | 90033 |

p3 identifies VDV 301-2-18 SystemMonitoringService V2.2, 08/2019. p4 Vorwort/Foreword: one bilingual publication with English-only technical descriptions; English foreword additionally contains irrelevant HTMLDisplayService paragraph, existing SMS-003 (not DRSMS22-001, which is broken TOC reference). Existing finding registry and fresh original agree, no new finding. p8 §1 Service SystemMonitoringService, §1.1 Tasks of the Service and its Usage: provides system-wide device/service information, queries information of all available DMS providers and provides it to other consumers; HTTP service. Literal maximum one SMS per IBIS-IP system, not a minimum presence mandate. Do not equate aggregate data with individual DMS data or turn purpose into all-operation mandate. German p7 source text available via official web PDF navigation, but web screenshot inaccessible; pending byte-pinned visible page before bilingual comparison. Earlier visible pp9–12 inventory retained. Raw SMS PDF absent from ZIP; CI verified exact pin, not fresh local raw PDF hash.

## Common V2.2 exact original

Re-downloaded archive 15459876490 / run 46592328474, 1046421 bytes, SHA256 a2ec6b33a141cb67edb25789d0e8a86c0e4bb3119ad1ae0cc5c3d4ebd01b136a matches GitHub metadata, CRC PASS. Manifest source COMMON_V2.2 SHA256 85168c2012e81a9a2186c98859f04f959d783b5e33b631104a1b90b29fceb203, 1411558 bytes, 55 pages, pin run 33614504943. All six 1324x1871 PNGs verified size, decode, SHA256, and visually inspected again:

| Printed page | Actual body locator | PNG SHA256 |
| --- | --- | --- |
| 11 | §1.13 Table 13 IBIS-IP.string | b6e47f978bdaa4744de8e53bb780735deddc5fd299716616e6267e00c1bce1fa |
| 18 | §§2.9/2.10 Tables 9/10 DataAcceptedResponse / DataAcceptedResponseData | 41019a06443f4c8aff9cb289afeea0091d05c8ea1d3dc4ffd66d35d0e802d740 |
| 32 | §§2.55/2.56 Tables 55/56 SubscribeRequest / SubscribeResponse | f7f2bb7b38b0c29b9a4812820ee672df961467a2f78d6ce0abb62a37aa1f61f5 |
| 34 | §§2.61/2.62 Tables 61/62 UnsubscribeRequest / UnsubscribeResponse | b68fec0dfd2463e912a39b191a50e7fb2ed7fe36f3c0146afa3dd2d08d55c6da |
| 38 | §3.11 Table 76 ErrorCodeEnumeration | 8aed2050426ae63489634164129054ba7a04a001654b9fb0d5c6aff422f56921 |
| 48 | §4.3.1 Functional Upgrade V2.1 | a4921ded0e2e10c5618773a8f60a30f73dd362e756759221d62fc46047b05730 |

Exact Common blob 468fee6d177e7185dbcd5d3f90cfb114e29e01ae and Enum blob 2a23b512379b18e8f122ac1272cef8229fb86283 re-fetched at parent. Compare literal field names and cardinalities:
- p32 Table 55 / p34 Table 61: Client-IP-Address mandatory, ReplyPort and literal Reply-Path optional. Executable name ReplyPath (no hyphen), not permission for alias. Generic Common roots exactly SubscribeRequest/SubscribeResponse/UnsubscribeRequest/UnsubscribeResponse, not SMS-qualified roots. No implication of HTTP endpoint.
- p32 Table 56: Active, Heartbeat, OperationErrorMessage all optional; advises Active if no error message. XSD sequence all optional, meaningful-data annotation advises at least one member. Empty structural response is not proof of subscription success.
- p34 Table 62: Active and OperationErrorMessage both optional; exact XSD UnsubscribeResponseStructure sequence requires Active, optional error. Existing CE-024 boundary; no relaxation of XML INVALID.
- p11 Table 13: IBIS-IP.string sequence required Value, optional ErrorCode. p38 Table 76 eight values agree exact enum; OperationNotSupported exists; p48 §4.3.1 records introduction V2.1. Enum validity alone is not support obligation, no universal unsupported encoding. Direct OperationErrorMessage/ErrorCode in a correctly correlated XSD-valid immediate response may be explicit report, not automated manufacturer verdict. Active/ErrorCode, Heartbeat/ErrorCode, ordinary data quality fields, free text, negative Active and transport errors must be distinguished. No mandatory unique representation established.
- p18 Table 9 both ordinary 1:1 rows, XSD exclusive choice, existing DRCOM10-002; Table 10 required TimeStamp/DataAccepted, optional ErrorCode/ErrorInformation. Presence of DataAcceptedResponse global type/root does not prove a specific SMS callback ACK binding. Keep DataAccepted response as separately available structure only until explicit applicability established. No new XML instance test or runtime matcher.

## GC V2.2 fallback required

Original archived GC raw artifact 9892036202 download returned HTTP 404 this cycle. Do not claim new raw verification from earlier DMS audit. Official web PDF https://www.vdv.de/301-2-sdes-v2-2-common-conventions.pdfx navigable as text; screenshot of p49 unavailable. Navigation identifies scope pp9/13, information transfer pp18–22, HTTP addressing pp28/34, operation calls, naming, subscription conventions, error/response rules pp35–43/44–51, uniqueness/startup pp52/54–55/57/59–60 and version history p70. Navigation is not pinned visual evidence. Request these pages via existing exact-pin fallback; expected SHA256 96cf4a146e0c7bfc12eb21a5701d73ed3c570d7689c9f738450cc783206af051, 1562305 bytes, 79 pages. Verify actual ZIP and images before normative use. No assumptions about universal SMS minimum service presence, Get/Subscribe/Unsubscribe support, callback payload root or callback HTTP/XML ACK. Review German SMS p7 in a subsequent exact-pin render because web screenshot failed; no separate dispatcher available to request both sources together here.

No new historical finding ID, no changes to XSD, obligation matrix, schema or validator. DMS 194/160/150/44, historical 192/192, zero automatic probes. Preserve gate_pending until independent source/context review, shared-model migration and full/final gates. No ai-mem update before milestone.
