# Phase C — SystemDocumentationService V1.0: independent Base V2.1 architecture and duty comparison

2026-12-07. PHASE-C-SDS-V10-TRANSFER-21. Parent 63dd9dc6b587ca75fdbdc087b0151715de4ce697; renderer 47741423378 and handoff 47741423276 SUCCESS on exact parent.

## Independent original evidence

New archive 16025609832, 4280973 bytes, independently computed SHA256 17b21f43ce43bd676485c5ba43329525520cecbe2101bef57d8915dceaf26dec matches GitHub metadata; reused archive 16000203032, 4093947 bytes, SHA256 de597e1c4721b87fd04b6d0579301ce63640079ca19e02c7f9da6598e58cc675 matches earlier verified metadata. Both downloaded anew, ZIP CRC clean. Both manifests identify VDV301-2_BASE_V2.1, official URL https://www.vdv.de/301-2-sds-v2-1-basicservices.pdfx, SHA256 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a /2671005 bytes, canonical pin evidence run33752224704, 130 physical pages. Verified every PNG in new archive pp41–52,59–67,75–76 (23) and reused archive pp53–58,68–74,77–81,114–115 (20), exact SHA256/size/full decode/dimensions1324x1871. Raw PDF not locally rehashed.

Actual 15 source pages individually opened and visually read, printed/physical numbers agree, footer 07/2018:
|Page|Bytes|PNG SHA256|
|---|---:|---|
|42|236222|ad1e622ef0184e04e6be9e9e2f7e50770f5e4a6f56173237468bea2531818e32|
|43|161882|b48b151bf42dab028b8b1f740aa07e0f46dcfb0da7738a37e428a8b43ff2b44b|
|48|192685|da1232151d7bf0e04be3ef8c9b7339a2a50aea51a4326d875262e6ba3d417aa6|
|49|164738|abe11c51c7aecc07c3bbada73150c7a750203305b5d2db5a84ac0c7b3ad2400b|
|53|204491|04ae62965ef87ce9c6dbf0e70773e24dc8efbf1b512d8f95755571ce017f6bce|
|54|247748|37915fc01c566fa4c77fe1c13ee31f5f1c380adcaa695afcdc0f30a8cb008f64|
|59|255012|dbff96634b2c621be91b7dea09afebbdf2e4c043c24ba87533158b9bf4c0d2c4|
|60|274200|db309cdda89ca2496e24bfa2ec048946aa14e111678e998d08742987112ff361|
|68|210290|37d94f1577d41ca736c84dcc145538c9d5ae8363e93b6529e3794a707f008caa|
|69|287303|8dc269da00538150a56274e410e4e171591d48dd786180f12fd60a3fa8e28202|
|70|259578|105121751ae04247b9712b4c8b25bbfbb553ae0efaaf8cf377172a069355c2fd|
|71|263970|1c93b0d6afb4443d92fafa797208385fe0a2dc7c31b33396164d31cf3474f40b|
|77|296065|44bfa63a9888b841a63359a61bb38ea6ce27dfb17c2e1e7cd8db349f19a9f3a1|
|79|239222|9ea4210cd2be49c62f4a8eb2238a92f4eb0dff72e054c250ddc67f7e1818ad6f|
|81|231146|73e96152b4547ee03894fa09b2fc68cca291e42a578c15de925fb6ff71856c83|

Other 28 entries technically verified, not newly visually read. Reused pp114–115 overlap previous SDS service-body evidence and are not new distinct source pages. SDS cumulative 17 distinct archives, 215 technically verified PNG entries (211 distinct source-page pairs after four duplicated Base V2.0/V2.1 entries), 178 actual visual views /174 distinct visually inspected source-page pairs (four repeated EN service pages). Targeted review, not exhaustive publication deep read.

## Actual source clauses and independent scope

- pp42–43 §§4.1.1.1/2 POST with data, GET without data, all Get operations HTTP-GET. No automatic probe or safety permission. p48 §4.1.2.1.4 termination requires another operation. pp48–49 §4.1.2.1.5 both boxed RetrieveLogMessages examples preserve the parenthetical requirement for the last ten log entries (German explicitly IBIS-IP, English IBIS). All four checked publications now corroborate this contextual requirement. No universal exactly-ten response, ordering, retention cap, mandatory positive count, inferred missing body or independent endpoint support decision from this example alone.
- p53 §4.1.3 direct Get=>Subscribe OR Unsubscribe; Subscribe=>Get AND Unsubscribe; Unsubscribe=>Get AND Subscribe. Scope same data structure and independently applicable support family. pp53–54 §4.1.4 differentiates bodyless Get from parameter-dependent Retrieve, which always provides a dataset; actual selected SDS request mandatory InformationType and NumberOfEntries controls. No extra Retrieve/Store family, no automatic support evidence.
- pp59–60 §5.1.1 direct German and English provider clauses name SDS GetSystemConfiguration as provisioning operation. Manufacturer-specific format/location; contents accessible and changeable via SDS interface, English explicitly only via such interface. No explicit StoreSystemConfiguration name in these paragraphs; positive functional editability evidence preserved, not silent unconditional Store duty or invocation authorization.
- pp68–69 §5.2 explicitly central architecture for interchangeable services on different devices, static service-to-device assignment unchanged in operation permits omission of SystemManagement and SystemDocumentation (German and English boxed best practice). pp69–70 §5.2.1.1 requires exactly one SDS on exactly one device and no further SDS after completed central automatic base-service startup. One DMS per device, one SystemManagement separately. Scope distinct from generic provider support and unknown architecture. Do not retroject later permission into historical documents.
- p71 §5.2.1.3.1 first SystemManagement client request obtains functional system configuration from SDS. p77 §5.3.1.3 explicitly names SDS/GetSystemConfiguration when SDS discovered; p79 Figure5 and p81 Figure6 illustrate exact operation. DMS status queries and Service Y subscription to historical SystemManagement are distinct, not SDS subscription evidence. No callback ACK/root/interval inferred.
- Direct provider clause, startup sequence and named examples independently corroborate Base V2.0, historical DE and earlier EN startup evidence. Final classification still pending historical EN §7.1.1 p39 and actual canonical condition expressibility. Preserve separate service presence, provider operation support, client behavior, family closure and operational permission. No unsupported encoding, new XML test, new finding identity, alias or XSD changes.

## Next bounded step

Request VDV301-2_V1.0_EN p39, exact pin e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 /2403598 bytes, evidence run37895410420. Earlier historical EN pp31–38,40–48 and DE p39 reviewed; p39 is a navigation target for direct configuration clause, not presumed wording. Verify archive/PNG bytes and visually read actual page. Then assess canonical condition representation and individually justify all six operations, including functional editability and last-ten evidence, with separate provider presence and conditional SystemConfiguration triplet. If current model cannot safely express a condition, explicitly document limitation rather than broadening its applicability. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No catalog/SDK/registry/runtime changes or new instance tests. Full gates and checked ai-mem milestone only after accepted transfer.
