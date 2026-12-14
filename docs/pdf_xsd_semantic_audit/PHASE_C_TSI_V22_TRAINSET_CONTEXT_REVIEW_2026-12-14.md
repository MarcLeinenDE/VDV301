# Phase C — TSI V2.2 original TrainSet context review, §§7–10

2026-12-14; PHASE-C-TSI-V22-TRANSFER-41. Parent `6a590c6546f1eb94e72c9e6e87cf378b38212d3e`. TSD-006 extended reference and dependent guard repair fully accepted: substantive schema49389088710/handoff49389088540 SUCCESS at 95f7790, actual ZIP16809125076 SHA256 470f3fb916b045210a53bdab4556e6a78d01bc0891a8a8c3093175316cb3e47e, CRC clean, all27 CSV and status files zero. Final state-only commit handoff49395271756/job152030033196 SUCCESS, real depth-2 log verified. The schema workflow path filters do not include CURRENT_STATE.json; no duplicate schema run required for that state-only closure. TSD21 manifest/schema, documentation registry and canonical operation catalog blobs unchanged across repairs.

## Actual original-source evidence

TRAINSET_V2.2 pinned official publication 08/2019, https://www.vdv.de/301-2-14-sdes-v2-2-trainsetservices.pdfx, SHA256 c1946694a1809933a9a4a23adff1c551effdb0a2fbc6a7f7f68faec0b0c7bd6e, 1744296 bytes, source pin33239594518, 54 pages. All three archived render ZIPs downloaded again; actual SHA256 and CRC checked, manifest source ID/hash/size/page count verified. All 54 distinct PNGs independently checked SHA256, size, dimensions, PIL verify and full decode. Actual artifact-to-run bindings re-fetched, size/digest match. Raw PDF not separately downloaded or rehashed; no OCR. In this checkpoint pages 41–50 visibly inspected individually at readable resolution; other 44 integrity-only, prior 54-page review and targeted TSI pp19–26,31,51–52 review retained.

| Artifact / run | PNG count | ZIP SHA256 |
|---|---:|---|
| 16728817462 / 49240253004 |35|7f2c8fd59df284ea8d50a47d849df547ad57e0c44ee42d462cb4671628395860|
| 14922903550 / 45402521643 |9|6e9fa8bbde483cb23c3548541c1a29ee4c012248980e547204d1610a6a37cf1f|
| 16720778011 / 49222151330 |10|da8ba8cbcf1965492a537aca8567aa7ded0bd5c608e55b8d067e0c3725c55852|

| Printed page | Artifact | Actual PNG SHA256 |
|---|---:|---|
|41|16720778011|2fb137a1c4f56ba4fe6a0c4e272d96a88198216f8c4f1cd2219862f8cb192f65|
|42|16728817462|5adfdfbee59305786eec6495765c201930ab989f632528751f9d95126583c251|
|43|16728817462|a04738bdd892a00faaf6d84555b3e77c8b26cb3a0cb87b2488a84d748947554f|
|44|16728817462|8cbca3b18d79d27553e8bb48c85c94197f4eefba768b16ecf9ddd920db2ac976|
|45|14922903550|a0ee3bd79cb999957f6e505721087291de679a5c44b0809c230696d160091d67|
|46|14922903550|2723da34cbce712dfabc1b3c234a3706607da79ae70476c809c6780f0bbe509b|
|47|16728817462|00053bbdc56a0bcc8784a39d63f74b0a361bd5e7e547ed3abe03b2568e35b004|
|48|16728817462|e3ced1fb16a5b33bdc37442104db066324460be5be166dee6b64b81ebd173e30|
|49|16728817462|ddd93d0b62d246e3c6422b460c79c4594aff36e7cb0bc223b32d38e7feece2fc|
|50|16728817462|aa416b63cbc5e5f781fef0229914cf768acff6ac57043d538586e780b3764899|

## Visible body results

- p41 §7 Service-to-Coach Assignment: trainset IP network mandates the ServiceName_CoachX_ name augmentation; ordinary vehicle/coach publication is separately described. Device manufacturer/name/ID suffix is a recommendation. No unconditional suffix for the coach-local TSI. Retain DRTRAINSET-001 and TSI negative comparison. DNS-SD names are not additional payload fields or support evidence.
- pp42–43 §8.1–3 Implementation Guide Line for existing IBIS-IP services: proxy publication depends on the existence of the underlying service and the project-specific selection. The proxy uses the same operations/functionality; HTTP forwarding or prefetching may be chosen by project. UDP master/multicast rules are different and not applicable to native HTTP TSI. No universal proxy duty, no inferred endpoint alias.
- p44 §9 Re-Initialisation of valid Services: trainset network communication must be reinitialized in the role-change context; the explicit persistence recommendation identifies TSM SubscribeTrainSetComposition, not blanket TSI persistence. §9.1.1–2 and p45 describe possible OBU implementation; RetrieveTripInformation and GetDeviceStatus examples are distinct from TSI.
- pp45–46 §9.1.3: non-OBU devices in the trainset network may use composition queries/subscriptions of TSM. The CCTV example depicts GetTrainSetCompositionResponse notifications and subsequent CISProxy resubscription. It is not a TSI wire binding, exact immediate ACK definition or callback receipt mandate. No inferred heartbeat interval or automatic probe.
- p46 §9.1.4: coach-only non-OBU devices do not need service reinitialization in that described context. TSI Get/Subscribe are described as usable when composition data are needed. This is positive scoped functionality, not a universal obligation for each implementation or manufacturer verdict. Visible GetTrainSetCompositon typo and erroneous TrainSetDataService attribution match existing DRTRAINSET21-003 and DRTRAINSET21-002. Re-fetched their semantic, source-locator and verified version-boundary records; both already include exactly this p46 V2.2 locus and V2.1 p44. No additional finding ID, scope change, alias or count. The likely intended comparison is TSM per existing evidence, not a rewritten source.
- p47 §10 introduction expressly marks cases as examples; pp47–50 §§10.1–10.4 concern DMSProxy, CIS/CISProxy, TSD RetrieveTripInformation and NLSProxy multicast. Schematic abbreviated service labels in these examples are not independently treated as complete literal SRV records. No extra TSI duty or endpoint inferred. p50 uses example multicast, no default assigned to TSI.

No visible active deletion marks on the reviewed loci. Strong counter-hypothesis considered: universal TSI duty or TSI lifecycle persistence could be inferred from correct composition requirements or TSM communication examples. The specific coach-local permission/context, separately named TSM persistence and explicitly illustrative project examples do not establish that inference. Prior §3/§4 partial-implementation and alternative-system context remains relevant. No new normative closure until cited Base2.0 and contemporaneous GC2.2 body conventions independently checked for this profile.

## Boundary and next action

Existing TSD-006 lifecycle reference manifestation V2.2 only, CE-024/025, TSI-001 and DRTRAINSET-002 dispositions unchanged. No new XML instance runs, no fresh exhaustive catalogue query, no XSD/registry/runtime/workflow/dependency edits. Historical192, supplemental17 incl4 documentation-only/0 implemented. Catalog29/39,430 recorded/387 reviewed/163 terminal/267 unresolved, zero probes. Remaining: actual original Base/GC body duty/transport/family/heartbeat/error review, exact selected generic immediate ACK vs callback binding, then executable TSI V2.2 standalone module and gates. This is an evidence-only intermediate checkpoint, not an accepted new profile.
