# Phase C — DoorStateService V2.1: referenced Common V2.1 original tables and selected V1.0 boundary

2026-12-05. PHASE-C-DOOR-V21-TRANSFER-17. Exact parent b3ee618b247bdf30d210500f61c305efdcbdc012, pinned renderer 47526200271 SUCCESS, depth-2 handoff 47526200251 SUCCESS. Intermediate original-source evidence; no canonical inventory, obligation, group model, finding or XSD changes.

## Original archive verification

COMMON_V2.1, official VDV-Schrift 301-2-1 V2.1 07/2018, https://www.vdv.de/301-2-1-sds-v2-1-commonstructure-enums.pdfx, 48 physical pages. Fresh canonical pin a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32 / 1274051 bytes / pin run 33608210402. Downloaded archive 15935163567, 1550693 bytes, independently computed SHA256 b8f9247a17071308de2a76d039a16b6955364d191040b4369b00753faf7bf70e matches GitHub metadata; CRC clean. Manifest source ID/hash/size matches canonical pin. Exact nine requested PNGs all independently verified SHA256, byte size, 1324x1871 dimensions and PIL decode; all nine actually visually opened. Raw PDF not locally rehashed; pinned runner verifies original bytes.
- p1 f17777a49eac1ef91b953de436d589d0454205d625b131430feb3258dfe56371
- p20 75067279efafefa68fcb73511de9aaa96d51bced329a3e743f236394b0562d4c
- p21 afb6e99a13e25f7a508a4512c0678cc5efc7dc3a47f515f172b6aae958e044dd
- p22 87a1e616ccc83a36f43b8c93d2c08f7c9c6f8167c7b8d1afd9ce70effdfb8677
- p30 30513db50a9880f987853ecdbab4d0fcafffda07ec9df09f804f021c6c94a036
- p31 4e59cf604ec6fc01d562cf775da328b2b215dfa001dc8f97e718f4bb1e817873
- p32 94e116911442f86f2799db72b3704e7a66c589f4339cf57d1024c68c908c127e
- p35 6c50d20bc2d2dfa823a15991fb378563711ad5287b3676100e723ab22649c09b
- p36 56b9ba4f2dc58a66a5e31be52d4026d7e46827fef538d1fdb8b72ac359f205a6

Actual printed page equals physical except cover. p1 explicitly identifies edition V2.1 07/2018; technical body English. p20–21 and p31 adjacent visible content only, not additional Door operations or duty evidence. Reopened previous Door archive 15926022683, SHA256 37d55e04b0c4d1d5464c0acf3338492e9828f7159a0033d6344ad5f23e8aa893, CRC PASS, all eight PNGs rechecked hash/size/dimensions/decode and source pin; p10/11 visibly reopened. Other six images not visually reread now.

## Six exact cross-references, independently compared

| Original Door V2.1 locus | Literal Common chapter | Actual Common V2.1 target |
| --- | --- | --- |
| p10 Table4 OpenState | 2.23 | p22 §2.23 Table23 DoorOpenState |
| p11 Table7 OperationState | 2.24 | p22 §2.24 Table24 DoorOperationState |
| p10 §2.2 / p11 §2.5 | 2.54 | p30 §2.54 Table54 SubscribeRequest |
| p10 §2.2 / p11 §2.5 | 2.55 | p30 §2.55 Table55 SubscribeResponse |
| p10 §2.3 / p11 §2.6 | 2.60 | p32 §2.60 Table60 UnsubscribeRequest |
| p10 §2.3 / p11 §2.6 | 2.61 | p32 §2.61 Table61 UnsubscribeResponse |

All six match the actual contemporaneous Common V2.1 original body; the same-era V2.1 publication is an independently corroborated documentary target, not an expressly versioned bibliography entry or proof that no other edition shares these numbers. Earlier 05/2017 Common chapter numbering differs. p14 generic bibliography does not establish explicit Common/Base version. Preserve distinction from exact tag-selected Common V1.0 and Enumerations V1.0.

p22 §§2.23/2.24 Tables23/24: each type has mandatory Value of own door enum, optional ErrorCode. §§2.22/2.25 Tables22/25 composite DoorInformation and DoorState corroborate historical types, but composite optional OperationState is not optional in service-local SpecificDoorOperationStateStructure. p30 Table54 and p32 Table60 each Client-IP-Address 1:1, ReplyPort 0:1, Reply-Path 0:1. Both selected V1.0 and comparison V2.1 XSDs use ReplyPath; existing CE-025, no normalization. Exact original body confirms current locator register, not old 2026-09-29 report: p30 Table55 is SubscribeResponse, p31 Table58 is TripSequence, not UnsubscribeRequest. Preserve old historical report as provenance. p30 Table55 / p32 Table61 both required choice Active OR OperationErrorMessage, distinct types, no Heartbeat. Same selected Common V1.0 shapes; no callback XML ACK authority from these immediate-response tables. p35 §3.9 Table73 exact four opening values, p36 §3.10 Table74 exact three operation-state values. p36 §3.11 Table75 ErrorCodeEnumeration contains exactly eight values including OperationNotSupported, in contrast to seven selected V1.0 values. V2.1 document and V2.1 comparison enum agree; selected V1.0 XSD still excludes added value. Earlier 05/2017 p26 Table70 confirms selected seven. No enum injection, alias, waiver, inferred unsupported semantics, or claim that this value in an arbitrary free-text Value is forbidden. No new XML instance test here.

The difference is a version-context boundary, not a confirmed new finding or manufacturer failure. Existing PCS-001 concerns a different service and is not automatically applied to Door. The Door reference points to type chapters rather than an express requirement to use the added code. Further normative transport/error review needed. Keep actual selected blobs abff0f3960e2ec7a9caaa9ddeb6efff8f4183805 / 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c / a9bea5bc73003ed91ded8519db06c32c4067831d. Comparison V2.1 Common 05977c9f86c7c9dd0b48f36a4a4e9be32e94659e / Enum 311464690ad60749ed8d326217787e4b8ed0b718 are not selected dependency resources. No global root invented. Current routing_overrides_v0.1.json has no Door-specific override; this is not proof of a global wire root or permission to create one.

## Next bounded general-conventions source review

Request exact VDV301-2_BASE_V2.1 source pin 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a / 2671005 bytes, 130 physical pages: p5–8 for navigation, p41–59 for contiguous relevant original communication/operation conventions, including already inspected §4.1.3 p53, §4.1.4 continuation, general transport, notation, subscription/callback and response/error semantics. Range selected from previously verified p41/42,52–58 and historical DMS evidence; exact section locators only after actual body review. Earlier raw Base archive unavailable; reuse no unverified artifact. No newer V2.2+ HTTP/heartbeat rule imported. Independently determine applicable documented method and role; distinguish bodyless operation from XSD anyType; separate local group element, type, wire root, immediate response and callback payload. Preserve unresolved if no service-specific callback binding or ACK, exact scope applicability or duty established. No new provider/client runtime implementation. After this review construct canonical Door module with independent inventory and normative duty assessment, explicit unknowns and full gate; do not extend group coverage merely by structural symmetry.

Counts unchanged 7/39 XML profiles, 200 operations, 166 reviewed, 156 individually classified, 44 unresolved; 42 canonical groups, historical 192 record IDs, zero automatic probes. No device tests, XSD changes, manufacturer verdict, new finding identity or ai-mem milestone until gated closure. SDK-TOOL-001 provider-first, SDK-CLIENT-001 deferred.
