# Phase C — VDS V2.0 standalone operation module preparation

2026-12-16; PHASE-C-VDS-V20-TRANSFER-44. Exact predecessor 44e07fff61ea05b493bf8ba268f5ab7ba31dc01d; final state-only handoff49797965646 SUCCESS. VDS-009 accepted; figure discrepancy remains report-only under v0.2, not a counted finding. Reopened previous full service, convention/boundary and documentary reports; no fresh original PDF visual inspection or catalogue search. Re-read all three selected schemas and independently verified identical Git blobs at official VDVde/VDV301 tag VDV-301-2.0.

## Exact executable and source-derived contract

- IBIS-IP_VideoDisplayService_V2.0.xsd fcfdadd3b62a584370cae326004050b4dc832e23
- IBIS-IP_common_V2.0.xsd 8608e3dcd665c197c34da7f6ec6af5a3758da164
- IBIS-IP_Enumerations_V2.0.xsd 27e3c183b00381d959622d13c10543123af8eef6

VDS V2.0 p12 Table1, pp13–15 §§2.6.1–2.6.6; six independent duties UNRESOLVED, not OPTIONAL. The exact five service globals and local group elements use choices, no Common or Enum globals. ListViewCapabilities GET no request, SetVideoView POST supplied request, SetNextViewIndex GET derived from the historical no-data rule (not service-explicit; pure-query wording tension; state-changing), GetDisplayState GET, Subscribe/UnsubscribeDisplayState POST generic types only. One ordinary DisplayState family; no List or control family peers. Independent applicability and support evidence required; no duty bootstrap, universal deployment or manufacturer fault from an unresolved baseline.

Three response types accept empty content via optional OperationErrorMessage branch. This does not imply semantic success. Keep VDS-002/003/004 existing executable findings and VDS-006 contextual notation; no schema repairs, aliases or new finding IDs. Exact Common request Client-IP-Address required, ReplyPort and ReplyPath optional; response Active OR OperationErrorMessage, not both or empty. No Heartbeat, no OperationNotSupported, no inferred callback payload or HTTP/XML ACK. InvalidOperation is a valid state but not a unique unsupported-operation classifier. Contextual UDP/status/media description does not establish a transport binding for callback. No new runtime or automatic probes.

## New independent module

Manifest sdk_manifest/service_operation_obligations_vds_v20_v0.1.json; strict schema sdk_manifest/service_operation_obligations_vds_v20_v0.1.schema.json; standalone validator tools/validate_service_operation_obligations_vds_v20_v0_1.py. Validator pins exact Git blob identity, checks actual service globals/group/choices, common lifecycle types and enum values; compares source pins and strict operation records. Mutations reject unsupported authority, root, duty, family, transport, runtime and ACK changes. Synthetic XML exercises all individual branches, ordered pairs (including repetition), empty boundary, state/view enum values, wrapper errors, absent generic/service-qualified roots and test-only Common lifecycle wrappers. XML validity does not establish physical support. Test wrappers created in a temporary directory, never in the normative schema tree. No external device requests; no secrets or real addresses, only documentation-range address.

CI change limited to registering the new files and new standalone step in the existing schema-audit workflow, preserving all previous checks. No dependency or XSD changes. No local execution claimed yet; gate pending. Security baseline applies to new validator: local synthetic data, no network resolution in XML parser, no production or privileged actions; not a product security release assessment. No claims of passing SEC-001–017.

Accepted catalog remains 32/39;443/400/169/274,100 ordinary +4 special, historical192,18 supplemental incl5 documentary/0 implemented. Full standalone schema/handoff required before integration into catalog; Memory update at VDS milestone.
