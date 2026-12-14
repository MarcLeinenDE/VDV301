# Phase C — TSI V2.1 authority and service-body preparation

2026-12-14; PHASE-C-TSI-V21-TRANSFER-40. Parent edf53f4c8291d2d2e744a69b68a3a0510b7dea39, exact final schema49274271164 and handoff49274271280 SUCCESS verified directly; final archive metadata16744995852 SHA256 839f7d1cd598fafb34b916479ea7fd3adf5716482ad3688812d6ee433f5003f3 (not downloaded). Independently rehashed actual integration archive16742086444,110883 bytes SHA256 2fee25e538993d96829bd03bb49709608a3cf51a3f37bd2b8d2f9396d14e1f06, CRC clean, all27 CSV/statuses zero, EV104/109 PASS, DMS6870 OK/109 negatives and aggregate1137 negatives, exact 1246 total, 13044 ordinary fixtures,113 ordinary negatives,111 catalog negatives, TSD21 24/38/20 and TSD22 34/85/92. Actual archive log confirms 28/427/384/163/264 and4 special families; frozen192, supplemental16 incl4 doc/0 implemented. Rechecked actual registration16734457781 and corrected standalone16739746671 archive digests/CRC/27 statuses/CSV exit0. AI-Memory PR1150 merged e0d53265f3ccafa264963a64b892644731755584 and three changed main blobs read back; F-20261214-003. Cleanup issue1151 due to absent connector ref-delete tool; no automatic sync.

## Selected exact authority

Fetched all fifteen file/ref combinations (work branch and upstream VDV-301-2.1 for V2.1, work branch and upstream VDV-301-2.2/2.3 for V2.2); all matching official blobs. Both include chains: TSI includes Common only, Common includes matching Enum, Enum no include. No additional active include. Prior exact earlier-tag/tree and catalogue checks from TSI-001 retained; no new exhaustive catalogue search.

| File | Exact work/official Git blob |
|---|---|
|IBIS-IP_TrainSetInformationService_V2.1.xsd|897f373e31b76aa23d8bc206854b042524e4c102|
|IBIS-IP_common_V2.0.xsd|8608e3dcd665c197c34da7f6ec6af5a3758da164|
|IBIS-IP_Enumerations_V2.0.xsd|27e3c183b00381d959622d13c10543123af8eef6|
|IBIS-IP_TrainSetInformationService_V2.2.xsd|7ab1f8f892bfcea2a8b8a055f07de92c143356f9|
|IBIS-IP_common_V2.2.xsd|468fee6d177e7185dbcd5d3f90cfb114e29e01ae|
|IBIS-IP_Enumerations_V2.2.xsd|2a23b512379b18e8f122ac1272cef8229fb86283|

V2.1 direct global/local group inventory: one same-name response root TrainSetInformationService.GetTrainSetCompositionResponse; no request root, no service-specific lifecycle roots, selected Common and Enum no global elements. V2.2 comparison only: same service root/local member, Common five generic roots, Enum eleven NetEx globals (not service operations), total17. Both exact TSI enum definitions CoachState Master/Slave/Neutral/Unknown and CoupledSide None/A/B/A+B. V2.1 response flat sequence CoachType optional IBIS-IP.string, CoachNumber required string, FrontCabin required string, RearCabin required string, CoachPositionInTrainSet required IBIS-IP.int, CoupledSide optional direct enum, CoachState required direct enum. All max1. No integer positivity constraint inferred from position annotation, no cabin-name enum inferred from prose. V2.2 only wraps same fields in SingleCoach 1..unbounded of SingleCoachInATrainSet. No invented request root, wrapper or alias, no schema substitution. Reopened TSI-001 historical semantic and version boundary entry, original 2026-11-28 report, actual EV109 code and current gate evidence. TSI-001 affected exact V2.1 only, V2.2 correction boundary. Do not count as new finding or expand runtime.

## Source body review checkpoint

All five existing original-render archive/run associations independently verified via actual GitHub listing; actual local ZIP SHA256/CRC matched. Manifests match registered exact pins, sizes and page counts. V2.1 8eb53f2e960d125382e22d9c58dff8685c041001cf39a87ed4d12bb266bbe12e /1708401 bytes/51 pages pin33226637254; V2.2 c1946694a1809933a9a4a23adff1c551effdb0a2fbc6a7f7f68faec0b0c7bd6e /1744296 bytes/54 pages pin33239594518. 17 targeted PNGs verified SHA256, size, dimensions, full decode (V2.1 pp19–26,39,48–51; V2.2 pp23–25,51). Six original pages visually reopened at full display. Other images integrity-only in this step. No raw PDF downloaded or OCR.

| Artifact / run | SHA256 |
|---|---|
|16705291962 /49184374464|34cfb1082989dd7d98a7fef0f990a05f29bf1fa9e2b32542fc25ce63c8abce4e|
|16718622907 /49215472736|61beb97cb75718cc7a103118c8386cc163ee9c8be017ad1e5a773227347c19b7|
|16728817462 /49240253004|7f2c8fd59df284ea8d50a47d849df547ad57e0c44ee42d462cb4671628395860|
|14922903550 /45402521643|6e9fa8bbde483cb23c3548541c1a29ee4c012248980e547204d1610a6a37cf1f|
|16720778011 /49222151330|da8ba8cbcf1965492a537aca8567aa7ded0bd5c608e55b8d067e0c3725c55852|

| Visually reviewed page | Original PNG SHA256 |
|---|---|
|2.1 p23|3036440479413fdc09345c022098a577e336510a4fe38db8dc325aaad87173d6|
|2.1 p24|5dcc5a96b9b5305d20283e84f708893fa8e4e47b72658f2239cf30712bc782a8|
|2.1 p25|97fa46cf2e031e4cf2507b4566cd655e68af773fa15968b148670b4ad13f8a8f|
|2.2 p24|f819a26753e9184af5e3aef00b19eed7fb8f55de8ae4dcb940f8ded4c9c08a18|
|2.2 p25|4e4c17bd747d5e490b1e10a7d4bbb6840b3aef3cdf3a70f5139c04dab6b14fe5|
|2.2 p51|af8a3b3ea5b655198fa94a39afa423e1cfde38b0424340ce4bd4ebd39125dce2|

V2.1 actual complete section4 pp23–25: §4.1 HTTP service proposed, Get/Subscribe/Unsubscribe proposed; note explicit alternative proprietary interfaces or VDV300/IBIS Zugbus, master OBU needs correct coach number/sequence/orientation, not proof universal TSI duty. §4.2 service provided in coach IP network of each coach; train computer can provide, alternatively OBU obtains information elsewhere and provides to other applications/devices. §4.3 base DNS-SD publication rule; bare service SRV example belongs to coach network, not DRTRAINSET-001. §4.4 HTTP based, TXT multicast and sntp-server not required per p24 continuation. §4.5 unnumbered inventory exactly GetTrainSetComposition, SubscribeTrainSetComposition, UnsubscribeTrainSetComposition; no optional markings, Get Response names actual root; other cells blank. §4.5.1.1 no request structure, detail §4.5.1.2 lists seven fields, p25 prose sequence per coach but diagrams flat (TSI-001). §4.5.2/3 generic SubscribeRequest/Response and UnsubscribeRequest/Response references to 301-2-1; no specific wire QName proven under selected type-only Common2.0. No strikethrough/deletion visible in reviewed active claims. Need independent general reference and obligation review: ordinary Get family rather than TSD parameterized model is plausible but not yet decided; generic ACK, callback-event/receipt, transport, applicability and duty must be reviewed before module. No universal endpoint/provider verdict.

V2.2 pp24–25 exact correction one or more SingleCoachInATrainSet, diagram wrapper SingleCoach 1..unbounded. p51 §11.1.2 both language history statements explicitly acknowledge former multi-coach limitation. §11.1.3 separate correction of CoupledSide enumeration description. **Candidate observation, not registered:** V2.1 p25 embedded schema table omits minOccurs=0 for CoupledSide and diagram appears solid, while exact V2.1 XSD has minOccurs=0; V2.2 p25 diagram/table show optional CoupledSide and explicit enum definition, p51 history calls out description correction. Need independent full locator/identity/baseline/runtime scan, diagram notation disproof and distinction from TSI-001's repeated-record cardinality and possible CoupledSide description omission. Initial semantic registry and v0.2 text scan find no separate CoupledSide ID; not exhaustive. Do not create ID or infer a new executable issue yet. Review both exact editions and actual history, do not transfer TSM diagram defect by analogy.

Next verify exact handoff, reopen V2.1 general scope pp19–22 and references pp48–51 (plus relevant surrounding pages as needed), exact cited Base/Common bodies and selected Common2.0 types, ordinary Get family clauses, comparison V2.2 network/lifecycle body and history. Complete independent review of three operations/duties and candidate CoupledSide disposition before module; historical192, supplemental16, accepted28/39, zero probes unchanged. No XSD, runtime, catalog, dependency, live, or new Memory change in this audit preparation.
