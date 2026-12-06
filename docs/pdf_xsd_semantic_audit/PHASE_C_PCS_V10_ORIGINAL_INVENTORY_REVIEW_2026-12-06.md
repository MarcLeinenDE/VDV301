# Phase C — PassengerCountingService V1.0: independent authority and two original publication contexts

2026-12-06. PHASE-C-PCS-V10-TRANSFER-19. Exact parent 58f1c96dc8644cb34f4df2da4b6a24ac2e1c43ce, final schema 47573651753 SUCCESS, final handoff 47573651744 SUCCESS. ai-mem F-20261205-329 present in current project index; previous milestone PR717 merged. Intermediate source review, no new canonical module or finding change.

## Independent profile selection and exact release history

Downloaded final schema result archive 15955895215, SHA256 df3d711a6f52c17ce95a741ddcc35c4effd24157d106e9f2d6f0a3e1a4fa37a2, CRC clean. Actual generated schema_profile_inventory_v0.1.json has 39 XSD service profiles and four non-XSD profiles. Exact next profile xsd:PassengerCountingService@1.0:official, schema IBIS-IP_PassengerCountingService_V1.0.xsd, direct/transitive dependency pool IBIS-IP_common_V1.0.xsd and IBIS-IP_Enumerations_V1.0.xsd, all official. No additional operational profile created for old packaging; both historical contexts must remain distinguishable.

Fresh connector retrieval from official VDVde/VDV301 tags:
- VDV-301-1.0 commit f5b53785f703e898632603eec3bfa3555a79fdba: service blob 600a3ee6290c630a4435fb06ca9803dabaceb788; aggregate IBIS_IP_V1.0.xsd 41289eaed2674a169fdf77a10a2eff293c76d5c4. Service has six complex types and no local PCS group/globals. Aggregate supplies four service-qualified global elements and four matching group members, also separately declares generic SubscribeRequest/Response, UnsubscribeRequest/Response and DataAcceptedResponse roots.
- VDV-301-2.0 commit f2569a91f0a7c737a0ca7c0280b28ad223d7ee08: service blob 4161872be76740abfdd1cddf96f8a736333fc8be, matches exact working branch file, includes four global roots and four group members directly. All six full named complex-type bodies including annotations equal after whitespace normalization; complete PCS group text equal after whitespace normalization. Both tags and working branch Common blob 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c and Enum blob a9bea5bc73003ed91ded8519db06c32c4067831d identical. No full aggregate equivalence implied. Exact selected standalone globals: PassengerCountingService.GetAllDataResponse, PassengerCountingService.RetrieveSpecificDoorDataRequest, PassengerCountingService.RetrieveSpecificDoorDataResponse, PassengerCountingService.SetCounterDataRequest, each mapped to same-named Structure type. No Get request group declaration, no service-qualified Subscribe/Unsubscribe/Set response group members; unlike PCS V2.1, exactly four locals. Historical aggregate generic roots do not authorize invented roots in selected standalone closure.

PCS-002 remains historical packaging non-defect, PCS-001 restricted to V2.1; canonical semantic/source registries freshly checked. EV-155 archived result PASS, old service only FAIL, aggregate PASS, later standalone PASS for one historical same payload sample; sample bytes not supplied by result, no new executable all-four-root matrix or EV-155 rerun asserted.

## Original document evidence

Existing EV-155 run 34447583426 artifact 10140238171, 2794459 bytes, SHA256 48e3f7ad728660a342124d42976f8a1c88670c06b5ba3a63f7475b462653f633 matches fresh GitHub metadata, local ZIP CRC PASS. Exact archived raw PCS_V1.0 PDF SHA256 372be7a5d39c72e4bf405e3058f5af3d809eb611ac3548b70c526788d364c402 / 918762 bytes / 18 physical pages, matches current pin (official https://www.vdv.de/301-2-8-sd-2017-03.pdfx). Locally rendered with existing PyMuPDF 1.26.7 at 160 dpi. Thirteen pages rendered (1,6–17); only ten actual pages p1,7–15 visually inspected in this cycle. Reproduction from archived exact bytes, not fresh network PDF retrieval. Exact inspected PNG hashes:
- p1 cdc069c47309c1b8ed9aa5221e019e8f0c4168130ba88cf3cd86f11bcaad1212
- p7 8f2624ab7b10ae2592bd1efd1aa12865d35588e830a11e41cb858b8c311f14dc
- p8 485743f7fd0ce2375fd5d1c0772be556869e1f5384fbd2cede9063bd97d749bd
- p9 0711e4de6109299854ec845267517f92afaef778d2070bfb5173aea76b14c9b2
- p10 889e4874c547a64cc44468c9674d666e206fce5dbe409025a7b41ee6271fe089
- p11 aff773129271e7e2ff9387f6c90f3ec6b31ae33ad98eae862a22d43089df2f72
- p12 b8de5d56233a6750edece8d17b1cae1900ed5cd0e50790ae49f6e62dd13dbd6a
- p13 50cfa0ea9d3ca33cee28396977c8b2c97f022990cac0c59fa86d8a6ab7b66b51
- p14 6ef59b47cc1a2279b5d62ddebf0b265d518203a58efa1077ea263b784740e495
- p15 afdfb891a4512eca4fbae26a44732587f92b814d0145e843cafd53f0a66b9329

2014 EN aggregate VDV301-2_V1.0_EN pin e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 / 2403598 bytes / 135 physical pages, https://www.vdv.de/301-2ses.pdfx. Existing pinned renderer run 46014266727 artifact 15205211510 (765148 bytes), ZIP SHA256 9abb4f636999f6f9331311f7f0ebc96477b49642705571a5303b4af5b779e392, CRC PASS, manifest matches pin. All three PNG hashes, byte sizes and 1323x1871 dimensions/decode checked and actual pages visually opened: p84 b197046c8c22242217f7c5c0b434246e7158fc2363dff399c6eb7404053078b0 (298626 bytes), p85 95645c54194fb4252960f46f11a60caecdda70b2830578df8c964abe9df5913f (252847), p86 aed7ed1880d8a7f1f82fc839c051f39dcd027288c7c761b1e9c8de7d31f956c2 (278491). Raw EN PDF not locally rehashed. No new render request necessary for these pages.

## Actual inventory and distinct source meanings

| Operation | 2014 EN visible body | 2017 standalone visible body |
| --- | --- | --- |
| Inventory | p85 §9.8.1 Table95 | p9 §1.2 Table1 |
| GetAllData | p85 §9.8.2 Tables96–97 | p10 §1.3 Tables2–3 |
| SubscribeAllData | p85 §9.8.3 | p10 §1.4 |
| UnsubscribeAllData | p86 §9.8.4 | p10 §1.5 |
| RetrieveSpecificDoorData | p86 §9.8.5 Tables98–100 | p11 §1.6 Tables4–6 |
| SetCounterData | p86 §9.8.6 Table101 and response prose | p11 §1.7 Table7 and response prose |

All five operation pairs independently checked, no optional marker in either inventory. GetAllData no request structure; one AllData or OperationErrorMessage in selected XSD and 2017 Table2, TimeStamp 1:1, CountingData 0:*; Retrieve one mandatory DoorID, SpecificDoorData or OperationErrorMessage, timestamp plus exactly one CountingData. Annotation list/empty-list contradicts executable required single DoorID; no waiver. SetCounterData DoorSetList 1:*, Common DoorCountingList, generic DataAccepted response. Subscribe/Unsubscribe distinct generic immediate structures. 2017 references Common §§1.22,1.51/1.52,1.57/1.58,1.21,1.9; p15 bibliography item (5) explicitly identifies VDV301-2-1, no edition number, item (4) VDV301-2 no edition. 2014 cites own aggregate §§10.22,10.51/10.52,10.57/10.58,10.21,10.9; these referenced bodies need separate verification. Do not copy 2018 Common/Base references into V1.0. No new optional operations, no PCS-001 unsupported rule.

2014 EN p84 §9.8 states per-door service for different suppliers and data changes on departing stop; HTTP required. 2017 pp7–8 §1.1 DE/EN explicitly one all-door service or per-door services; two client usage methods. Method1 continuously increments without reset, overflow possible; update on increment/fixed interval example five seconds, at end of counting after door closes (needs door state) or leaving stop (needs movement information); alternatively GetAllData current values. Method2 query on departure then reset after successful receipt; requires departure context and only one consuming application to avoid interference. EN p8 explicit exclusive use of one method per application. Historical publication descriptions differ even while service schema version stays 1.0. Do not project later scope/cadence backwards or turn the earlier per-door wording into a universal current mandate. No provider exclusive support inferred, no automatic reset or live probes.

2017 p12 §1.8 both languages: Regular valid count values, Defect/Other/Sabotage invalid count values; receiver treatment separate from XSD validity. Selected CountQuality optional by exact Common declaration; missing quality does not prove Regular. pp13–14 §1.9 classification: Unidentified vs classified, Adult+Child persons, Wheelchair/Pram/Bike objects, project-specific child height threshold, no invented fixed threshold. Same candidate DE rule2 omission of Other vs EN includes Other as previously seen in V2.1, EN prose Others, Wheelchair vs executable WheelChair. Existing DRCOM10-006 lexical issue is separate from semantic rule2 wording; no new identity or runtime predicate. VDV457 mentioned, contents not inspected here; do not import new requirements.

2014 Table96 Data/ErrorMessage vs selected AllData/OperationErrorMessage; Table99 Data typed AllData vs actual SpecificDoorData and adjacent Table100 SpecificDoorData structure with CountingData 1:1. 2017 Tables2/5 correct. Fresh visible originals corroborate historical candidate observation already recorded in SOURCE_LOCATOR_REVIEW_PCS_002_2026-11-27.md. Keep separate from packaging non-defect, not promoted to confirmed finding or runtime rule. No new XML acceptance test claimed in this cycle.

## Next bounded step
Review exact EN 2014 referenced Common and general conventions (including earlier p36 group rule and transport/version/instance scope), applicable contemporaneous Base V2.0 for 2017 with actual bibliography and independent original Common V1.0 pp9,12,13,20,22,25,26 (existing archives reusable), not Base V2.1 by inheritance. Reuse prior DMS general-conventions evidence only after exact source/body verification; render only missing pages. Verify both language tracks where independently available; DE historical aggregate service absence not inferred as proof of nonpublication. Then build canonical V1.0 profile alongside unchanged V2.1 module bytes or separate V1.0 module with independent validator; five unmarked duties require independent evidence, one possible conditional AllData triplet, distinguish 4 actual globals/locals and historical aggregate generic roots, no inferred callback ACK or support. All counts unchanged 9/39, 218 operations, 184 reviewed, 161 classified, 57 unresolved, 46 groups, 192 historical records, 0 automatic probes; no XSD, finding, runtime or ai-mem change. Full gates required for canonical transfer.
