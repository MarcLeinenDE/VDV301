# Phase C — DoorStateService V2.1 original inventory and role evidence

2026-12-05. PHASE-C-DOOR-V21-TRANSFER-17. Parent a89406fdce9476b52d0de80b0c1ebdc1d3114b8e; exact parent planning handoff 47505276552 SUCCESS. Original preparation HEAD ca2a737fe18e94a8e8a5bf6f8ec69243d83a343e / pinned renderer 47504865065 SUCCESS / handoff 47504865056 SUCCESS. No canonical module/classification/count change yet. The deferred SDK-TOOL-001/SDK-CLIENT-001 sequence remains unchanged.

## Independent original source inspection

DOOR_V2.1, official VDV 301-2-15 07/2018, https://www.vdv.de/301-2-15-sd-v2-1-doorstateservice.pdfx; exact accepted SHA256 7413c99f2910f125947213561658ae9c808952d5b57700d155b939c899de26e8, 851513 bytes, 16 physical pages. Artifact 15926022683, 1202753 bytes, independently computed ZIP SHA256 37d55e04b0c4d1d5464c0acf3338492e9828f7159a0033d6344ad5f23e8aa893 matches GitHub; CRC PASS. Exact manifest source ID/hash/size and canonical pin checked. Eight PNGs independently verified SHA256, byte size, dimensions 1324x1871 and PIL decode; all eight visually opened. Physical and printed pages agree except cover unnumbered. Raw PDF not locally rehashed; runner verified source pin.
- p1 bc059e744a0d8fbab47e94b2c20595bc66f1099f5bfeed4e308542563267f8a3
- p7 66610d770f49b3a76d8ac0ea15860576a7f809bbc18ee6b593264d6b9bc99f47
- p8 eb1f5f0c6f2ac77ee094e92a2ea8485ea0db48041d916b65e2eebd25af4d7131
- p9 0aa5447c81474719a89816d6128f0e371e708f58d4c0be82fef327a3df58c9f6
- p10 23b1742581fb2a41887702afc6d72bf86c6a3680c64a8b03c079a44640d6e25b
- p11 6655c4c27c55acf2dfd35f8a3f2ceb8aafb1f764a4e1e96a30f17a39f669fdb6
- p12 4e9ab26220257e6d191fc3aa104b67b1cd2c5c3b062622955118ed2c1416f14b
- p13 b52d1679785473647ef829e4c763fc8b4d82ab281d3c621e4b19540a3aeba24c

p1 cover verifies edition. p7 §1.1 Aufgaben des Dienstes und die Nutzung / p8 §1.1 Tasks of the Service and its Usage independently corroborate provision of door-specific open and operation state, timestamps accurate to seconds to support VDV 457-2 raw passenger-counting dataset. Digital door release alone is neither actual open state nor door-specific; typical providers FMS-CAN-access device and APCS. Explicitly multiple instances allowed: one service for all vehicle doors or separate service per door. No exact compulsory vehicle/device minimum count proved by this passage. Distinguish purpose, topology, provider obligation and deployment acceptance requirement. Do not equate release signal with OpenState or infer mandatory service from typical use. Do not infer update interval from timestamp accuracy.

p9 §2 Operations of the DoorStateService, Table 1 Description of Operations of DoorStateService: actual literal ordered printed rows (operation cells, request/response pair per row):
1 GetDoorOpenStates
2 SubscribeDoorOpenStates
3 UnsubscribeDoorOpenStates
4 GetDoorOperationStates
5 SubscribeDoorOpenStates [copied name]
6 UnsubscribeDoorOpenStates [copied name]
7 RetrieveSpecificDoorOpenState
8 RetrieveSpecificDoorOperationState
Six distinct printed names in eight operation rows. Preserve literal evidence; do not deduplicate into six real operations or introduce aliases. Detailed p11 §2.5/2.6 expressly names SubscribeDoorOperationStates / UnsubscribeDoorOperationStates and uses Common structures; exact official XSD declares those separately. Existing DRS-001 confirmed again; no new finding identity. Resolved documented inventory eight exact operations:
| Operation | Request type | Immediate response type | Actual detailed source |
| --- | --- | --- | --- |
| GetDoorOpenStates | none | DoorStateService.GetDoorOpenStatesResponseStructure | p9 §2.1.1/2.1.2 Table2; p10 Tables3–4 |
| SubscribeDoorOpenStates | SubscribeRequestStructure | SubscribeResponseStructure | p10 §2.2 |
| UnsubscribeDoorOpenStates | UnsubscribeRequestStructure | UnsubscribeResponseStructure | p10 §2.3 |
| GetDoorOperationStates | none | DoorStateService.GetDoorOperationStatesResponseStructure | p10 §2.4.1/2.4.2 Table5; p11 Tables6–7 |
| SubscribeDoorOperationStates | SubscribeRequestStructure | SubscribeResponseStructure | p11 §2.5 resolves copied row5 |
| UnsubscribeDoorOperationStates | UnsubscribeRequestStructure | UnsubscribeResponseStructure | p11 §2.6 resolves copied row6 |
| RetrieveSpecificDoorOpenState | DoorStateService.RetrieveSpecificDoorOpenStateRequestStructure | DoorStateService.RetrieveSpecificDoorOpenStateResponseStructure | p11 §2.7/2.7.1 Table8; p12 §2.7.2 Table9 |
| RetrieveSpecificDoorOperationState | DoorStateService.RetrieveSpecificDoorOperationStateRequestStructure | DoorStateService.RetrieveSpecificDoorOperationStateResponseStructure | p12 §2.8/2.8.1 Table10 / §2.8.2 Table11 |

Table1 introductory sentence describes supported operations, no optional marker or per-device implementation legend in table. This is stronger source wording than bare XSD membership, but do not yet promote all eight to unconditional provider duties; evaluate exact applicable general conventions and service-instance/context scope separately. Two documented complete triplets: DoorOpenStates and DoorOperationStates. Two RetrieveSpecific operations take DoorID and return current specific state or error (unknown door is example); no synthetic Retrieve peer or alias. Both Gets expressly no request structure. Table2 and Table5 choice of data and OperationErrorMessage. Tables3/6 TimeStamp + 1:* respective DoorOpenStates / DoorOperationStates; Tables4/7 per-door TimeStamp, DoorID, OpenState or OperationState all 1:1, respective Common data types. VDV -1:1 is choice notation, not negative cardinality. The detailed subscription and termination sections refer to VDV301-2-1 chapters 2.54/2.55 and 2.60/2.61. Tables4/7 refer to chapters 2.23/2.24. Do not equate cited document chapter numbers to actual selected Common V1.0 PDF section numbers; review referenced document version and exact selected dependency independently. No concrete callback payload/ACK established by these paragraphs alone; no automatic heartbeat field transfer.

p12 Tables9/11 show OperationErrorMessage while exact XSD has ErrorMessage for Retrieve (DRS-002), Get uses OperationErrorMessage. Table9 success row describes operation state despite DoorOpenState/SpecificDoorOpenState and Table4 (DRDOOR21-002); fresh p10 Table4 corroborates explicitly. Four shortened Retrieve operation description cells in Tables8–11 remain DRDOOR21-001, correct names in headings/captions and surrounding operation prose; no alias. DRS-003 untyped local Get declarations retain xs:anyType semantics; distinction between bodyless operation and permissive XML declaration, no invented global or empty type. DRS-004 annotation-only spelling unaffected. Historical DRS-002/003 executable EV-111 and all existing historical findings preserved; no fresh instance validation claimed. p13 list of tables navigation only; actual captions on p9–12 already visible.

## Fresh selected Common V1.0 structural read

Exact historical working file from tag-verified dependency closure (preparation report), Common V1.0 blob 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c:
- SubscribeRequestStructure and UnsubscribeRequestStructure each sequence Client-IP-Address (required IBIS-IP.string), ReplyPort (0:1 IBIS-IP.int), ReplyPath (0:1 IBIS-IP.string). Preserve exact selected ReplyPath vs historical PDF Reply-Path CE-025.
- Both immediate response types are xs:choice Active (IBIS-IP.boolean) OR OperationErrorMessage (IBIS-IP.string); neither contains Heartbeat. Do not import later Common sequence or Heartbeat member; general protocol heartbeat applicability and potential documented mismatch remain to be independently assessed. No new XML acceptance claims.
- DoorOpenStateStructure / DoorOperationStateStructure each sequence Value of its respective enum and optional ErrorCode. IBIS-IP.string = Value xs:string plus optional ErrorCode. Exact enum V1.0 (tag verified earlier) lacks OperationNotSupported.
- DOOR XSD group-local 16 declarations, no service-local globals; separate document root authority/context resolution needed. Never infer a genuine global root from a local declaration.

## Next original dependency review

Canonical COMMON_V1.0 (document ID label, actual PDF edition must be verified), https://www.vdv.de/301-2-1-sds.pdfx, accepted pin a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf / 892769 bytes / run 33275626001. Historical actual locator CE-025 and TKT-003: p20 §§1.51/1.52 Tables51/52, p22 §§1.57/1.58 Tables57/58. DRCOM10-007 p26 enum reference. Request p1,4–6,20,22,26 as initial original evidence, navigation pages only for locating missing door structures, error enum and references. Review actual visible sections; request missing pages separately as necessary, including Door publication references and potentially referenced Common document edition. Base V2.1 §4.1.3 p53 independently reverified earlier in exact shared-rule reassessment (artifact 15890502273); reuse only after verifying exact source archive and original visible body for applicable claims. Then decide how to represent verified inventory with exact roles, separately normative duty and callback/transport boundaries. No new canonical profile count before full gate. No automatic probes, live requests, manufacturer verdict, XSD edits or simulation development.
