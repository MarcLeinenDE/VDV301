# Phase C — DoorStateService V2.1 independent transfer preparation

2026-12-05. PHASE-C-DOOR-V21-TRANSFER-17. Parent 16849c1a544df7159e71000f3bc4be313d0f0ea8; terminal shared subscription family model verified exact final schema 47503726452 and depth-2 handoff 47503726471 SUCCESS. Final archive 15925922219, 99550 bytes, independently computed SHA256 f3bdea9d5ba18bf79664c1896ac97955c03722f3353bc03cf43aeca32c35be65 matches GitHub; CRC PASS; 27 CSV exit codes and 27 status files all zero; DMS 6870 OK/109 controls/6884 combinations, SMS 206 evidence checks, catalog 27 controls, family 5754 fixtures and 18 rejected mutations. Memory F-20261205-327 PR https://github.com/MarcLeinenDE/ai-mem/pull/688 merged into main d4f10a57ef8ae200cfa7d6fe38f7976e93a37b0b and read back; own cleanup issue 689 (connector has no delete-ref). Prior model and all historical rows retained.

## Selection from actual generated inventory

Read generated schema_profile_inventory_v0.1.json from exact verified terminal ZIP; SHA256 60106bc115994ea1b2516ae9cd48dc56bedff3adecf6a9377fc6ce0c3f1769ef. 39 XSD service profiles, 7 already inventoried, 32 remaining. Choose xsd:DoorStateService@2.1:official as next independent profile: one official profile for this service, distinct two Get families and two Retrieve-specific operations, historical V1.0 dependency closure in V2.1 service. Tests catalog specialization without presuming DMS/SMS family or same-number dependency semantics. This is a sequencing decision, not a normative claim. No new profile count or obligation credit in preparation.

## Fresh exact upstream tag / selected bytes

VDVde/VDV301 tag VDV-301-2.1 resolves directly to commit 585e0bea34b64887db4276f1c94d5f3e78f06c66. Fetched all three actual files from both exact working HEAD and tag; exact Git blobs and contents equal:
- IBIS-IP_DoorStateService_V2.1.xsd abff0f3960e2ec7a9caaa9ddeb6efff8f4183805
- IBIS-IP_common_V1.0.xsd 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c
- IBIS-IP_Enumerations_V1.0.xsd a9bea5bc73003ed91ded8519db06c32c4067831d

Service includes Common V1.0 and Enumerations V1.0; Common includes Enumerations V1.0, enum has no further includes. The earlier provenance correction AUDIT_CORRECTION_DELTA_DOOR_V21_BLOB_PROVENANCE_2026-08-29.md is independently corroborated; no later Common substitution. ErrorCodeEnumeration exact seven values: DataEstimated, FaultData, NoScheduleDataAvailable, DeviceMissing, NoServiceResponse, ImportantDataNotAvailable, DataNotValid. OperationNotSupported is absent from exact selected enum. Do not copy unsupported-response semantics from later versions.

Fresh static XSD inspection: DoorStateServiceGroup contains 16 group-local members (8 name pairs), two untyped Get requests, four Common Subscribe/Unsubscribe request/response pairs, two RetrieveSpecific pairs with explicit service types. No service-local global elements. This is structural candidate inventory, not yet PDF-backed operation inventory or support. Exact group members:
- GetDoorOpenStatesRequest — untyped
- GetDoorOpenStatesResponse — DoorStateService.GetDoorOpenStatesResponseStructure
- SubscribeDoorOpenStatesRequest — SubscribeRequestStructure
- SubscribeDoorOpenStatesResponse — SubscribeResponseStructure
- UnsubscribeDoorOpenStatesRequest — UnsubscribeRequestStructure
- UnsubscribeDoorOpenStatesResponse — UnsubscribeResponseStructure
- GetDoorOperationStatesRequest — untyped
- GetDoorOperationStatesResponse — DoorStateService.GetDoorOperationStatesResponseStructure
- SubscribeDoorOperationStatesRequest — SubscribeRequestStructure
- SubscribeDoorOperationStatesResponse — SubscribeResponseStructure
- UnsubscribeDoorOperationStatesRequest — UnsubscribeRequestStructure
- UnsubscribeDoorOperationStatesResponse — UnsubscribeResponseStructure
- RetrieveSpecificDoorOpenStateRequest — DoorStateService.RetrieveSpecificDoorOpenStateRequestStructure
- RetrieveSpecificDoorOpenStateResponse — DoorStateService.RetrieveSpecificDoorOpenStateResponseStructure
- RetrieveSpecificDoorOperationStateRequest — DoorStateService.RetrieveSpecificDoorOperationStateRequestStructure
- RetrieveSpecificDoorOperationStateResponse — DoorStateService.RetrieveSpecificDoorOperationStateResponseStructure
Get responses choice of respective data branch or OperationErrorMessage; RetrieveSpecific responses choice of DoorOpenState or DoorOperationState respectively versus ErrorMessage (not OperationErrorMessage). Both Retrieve request types contain DoorID (IBIS-IP.NMTOKEN). No synthetic global roots or operation aliases. Bodyless Get vs Retrieve with request payload, immediate response vs notification callback, HTTP ACK vs XML ACK remain separate. Existing historical root/type and PDF findings must be preserved; no new tests or claims of provider support from group inventory.

## Original publication preparation

Canonical registered DOOR_V2.1, VDV 301-2-15 V2.1, 07/2018, bilingual publication, technical service part English. Official https://www.vdv.de/301-2-15-sd-v2-1-doorstateservice.pdfx; accepted source SHA256 7413c99f2910f125947213561658ae9c808952d5b57700d155b939c899de26e8, 851513 bytes, 16 pages from historical evidence, source pin run 33241913638. Source review DRDOOR21-001 and DRDOOR21-002 record printed p9 §2 Table1, pp11–12 §2.7/2.8 and Tables8–11, previously verified p1/p9/p11/p12 render artifact 14234584210. Prior wrong shortened Retrieve names and OpenState versus OperationState semantic descriptions are existing findings; no duplicate identity. DRS-002 separate response element-name defect and DRS-004 annotation spelling; no alias or waiver. Historic source evidence remains valid; fresh original pages not opened in this preparation.

Request fresh pinned source p1,7–13 to cover publication identity, purpose, exact inventory, request/response context, subscription details and reference boundary. Independently verify ZIP digest, CRC, source-pin metadata, all PNG hashes/size/dimensions/decode and actual visible printed bodies, independently transcribe full operations and roles. Then examine applicable Base V2.1 p53 convention and exact Common V1.0 original response structures and enum (not Common V2.1), source references, service-specific support strength, any callback/transport authority. Family model only after documented family scope confirmed, independently evaluate direct vs closure vs observed support vs separate baseline. Preserve no manufacturer release, no XSD edits, no auto/live probes. Existing catalog and 42 group regression unchanged until independently justified extension. Full gates required for new canonical module. Counts unchanged 7/39 profiles, 200 ops, 166 reviewed, 156 individually classified, 44 unresolved; historical 192 IDs. No additional memory milestone until completion.
