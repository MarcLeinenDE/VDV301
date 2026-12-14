# Phase C — TSI V2.1 scope, reference and ordinary-family review checkpoint

2026-12-14; PHASE-C-TSI-V21-TRANSFER-40, parent 3b994b18f313347d3f3d1bd76d20f6b6a6cc03a8. Exact preparation handoff run 49280067413 SUCCESS, job 151620278899 actual log reports self-contained and internally consistent state, supplemental 16/4/0. Previous TSD final and Memory checkpoint preserved; no new Memory milestone. This is a partial evidence checkpoint, not catalog acceptance or finding registration.

## Reused original renders

Actual local ZIP SHA256 and CRC checked, matching digest references in the TSI preparation, TSD V2.1 full source/reference and obligation review reports. All 238 PNG entries across 13 archives individually checked SHA256, byte size, dimensions and full PIL decode. Manifests match registered source hashes and sizes; no raw PDF downloaded or independently rehashed. Direct individual artifact metadata endpoint rejected by connector; prior recorded archive/run associations retained rather than claimed newly verified. No OCR. Visually reopened only the 26 pages listed below, all others integrity-only in this step.

| Source | Artifact | PNGs | Actual ZIP SHA256 |
|---|---:|---:|---|
| TRAINSET_V2.1 | 16705291962 | 36 | 34cfb1082989dd7d98a7fef0f990a05f29bf1fa9e2b32542fc25ce63c8abce4e |
| TRAINSET_V2.1 | 16718622907 | 15 | 61beb97cb75718cc7a103118c8386cc163ee9c8be017ad1e5a773227347c19b7 |
| TRAINSET_V2.2 | 16728817462 | 35 | 7f2c8fd59df284ea8d50a47d849df547ad57e0c44ee42d462cb4671628395860 |
| TRAINSET_V2.2 | 14922903550 | 9 | 6e9fa8bbde483cb23c3548541c1a29ee4c012248980e547204d1610a6a37cf1f |
| TRAINSET_V2.2 | 16720778011 | 10 | da8ba8cbcf1965492a537aca8567aa7ded0bd5c608e55b8d067e0c3725c55852 |
| COMMON_V1.0 | 16342363242 | 20 | ec56f7d4c3290cb2848d7f016d2f44b25fc6fcf4286f312e222de85bc37d5f0c |
| COMMON_V1.0 | 16362474663 | 16 | 0c0868950ed08c882ae3e300cfcab422e350607c862a25d3df61284250afae58 |
| COMMON_V2.0 | 16016203311 | 14 | 1325213a6a30980dd1d6f2ca539a9b516f3e3e1e4d0b1e6a5145c4ee322aa399 |
| COMMON_V2.0 | 16061307452 | 24 | 89070ede92ebd9fc691b2ea60811ca89302126e0a2d4e1d52c0b9572c9bfe377 |
| VDV301-2_BASE_V2.0 | 16064305566 | 27 | a1520f5c97e7abb920b7fc0ba27f5f20443a8fbd63564a4b93ec55f718bc7bab |
| VDV301-2_BASE_V2.0 | 16022563629 | 12 | d06639b6faa161b12b7ccf9a3c467c7c2a73c9867fc4a5d4cdc14d18df710e7e |
| VDV301-2_BASE_V2.0 | 16025190365 | 11 | 1ca13b43668c6c6b73d7ce0d8fa4933b78614593133091fabb51fc55ab51e307 |
| VDV301-2_BASE_V2.0 | 16000190115 | 19 | 56ea004bb5ee82b7baab4f6ce17747ec1de818ed9d392749a526a9a28619b9ab |

Visual scope: TRAINSET_V2.1 pp19–25,48–51 (p51 physical back cover); TRAINSET_V2.2 pp23–26,51; COMMON_V1.0 pp20,22; COMMON_V2.0 pp28,30; Base2.0 pp41–42,46–47,52–53. No active deletion markings apparent on the material rows/clauses. The earlier preparation report provides exact TSI page hashes; the other page hashes are reconstructable from the verified manifests.

## Scope and reference distinction

V2.1 pp19/21 §3.1 explicitly allows partial service and partial operation implementation, in both languages. §3.2(a) requires correct identification of coach number, order and orientation; §3.2(f) requires reinitialization of communication after composition change. pp20/22 §3.3 describes coach-local publication versus trainset-specific services. p23 §4.1 proposes TSI and explicitly allows other technical solutions (proprietary or VDV300); master OBU needs correct information, not an unconditional TSI presence verdict. §4.2 locates the provided service in each coach IP network; train computer or OBU may provide it. §4.3 bare SRV name is coach-local, a negative control for DRTRAINSET-001. p24 TXT multicast/sntp-server not required and §4.4 HTTP. V2.2 pp23–24 retain these clauses; p26 retains generic lifecycle references. V2.1 p48 §10.4 is a possible NLS proxy use case, not an extra TSI operation; p49 is actual references body: (1) Base V2.0 02/2018, (2) Common 05/2017. pp50–51 are imprint/back cover, not further obligations.

The bibliographically cited May 2017 Common (registered COMMON_V1.0) is distinct from the selected exact Common V2.0 XSD. Original Common May 2017 p20 §§1.51/1.52 T51/52 and p22 §§1.57/1.58 T57/58, Feb 2018 p28 §§2.54/2.55 T54/55 and p30 §§2.60/2.61 T60/61 give matching lifecycle request/response semantics: required Client-IP-Address, optional ReplyPort and printed Reply-Path, exclusive Active or OperationErrorMessage. Existing CE-025 spelling discrepancy applies as documented, no alias. Exact selected Common V2.0 blob 8608e3dcd665c197c34da7f6ec6af5a3758da164 lines867–892: SubscribeRequestStructure and UnsubscribeRequestStructure use ReplyPath, not Reply-Path; both response types use one xs:choice Active or OperationErrorMessage. No Heartbeat field in these exact response types. DataAcceptedResponseStructure lines893ff is distinct. No generic root inferred from these type declarations; no new callback QName, HTTP receipt body or heartbeat rule inferred.

## Ordinary Get family (review checkpoint)

Base V2.0 pp41–42 §4.1.1.1/2 distinguishes POST with data from GET without data; p46 §4.1.2.1.3 describes notification on change; p47 §4.1.2.1.4 termination operation required for an established subscription; §4.1.2.1.5 normally excludes parameter-dependent Retrieve subscriptions; pp52–53 §§4.1.3/4.1.4 explicitly link Get/Subscribe/Unsubscribe and separate Get from Retrieve. TSI V2.1 p24 unnumbered §4.5 inventory contains three operations; §4.5.1.1 no transmitted request structure, §4.5.1.2 exact response; p25 §§4.5.2/3 generic request/response structures. Consequently documented methods GET / POST / POST, ordinary Get family rather than TSD's explicit parameterized Retrieve exception. Distinguish specification family existence and conditional lifecycle duty from universal provider presence; no automatic probe or definitive provider verdict. Generic acknowledgement is not delivered data or callback receipt. Further Base publication/TXT/response-choice/error context and §9/§10 use-case review before operation module; do not conclude exact callback method, body or receipt rule solely from these pages.

## CoupledSide candidate: independently reproduced, not registered

Re-fetched exact TSI V2.1/2.2 work and official tag files; matching blobs 897f373e31b76aa23d8bc206854b042524e4c102 and 7ab1f8f892bfcea2a8b8a055f07de92c143356f9. Both explicitly use minOccurs=0 for CoupledSide, enum values None/A/B/A+B identical. V2.1 p25 actual §4.5.1.2 embedded expanded XMLSpy schema display has no minOccurs for CoupledSide; diagram has solid box and line. Same page CoachType explicitly minOccurs=0 and dashed box/line, a local disproof control against all boxes being mandatory or graphical style arbitrary. V2.2 p25 embedded declaration explicitly minOccurs=0, dashed CoupledSide box/line, while CoachState remains solid. V2.1 p24 prose already lists all four enum values (not an omitted lexeme); V2.2 p24–25 adds explicit enumeration depiction, p51 bilingual §11.1.3 calls description correction. Do not equate history description correction automatically with optionality correction or register a second missing-enumeration defect. TSI-001 concerns record repeatability, not this field. Registry scans: full 192 semantic entries have CoupledSide only in TSI-001 flat sequence context; 192 locators mention optionality as XSD context in TSI-001/TSM-001/002/003; 192 version boundary entries and runtime mapping no separate CoupledSide identity; supplemental v0.1 12 and v0.2 4 entries no CoupledSide issue. Need inspect TSM V2.1 p30 and V2.2 p31 diagrams and existing TSM-003 for shared stale depiction/identity, explicit frozen register/correction overlay and evidence scan, exact adjacent scope and synthetic acceptance evidence if appropriate. No ID or SDK change before that disposition.

Next: finish these remaining source/identity/disproof and obligation checks, then prepare module only if appropriate. Historical192, supplemental16 (4 documentation-only), accepted28/39, zero automatic probes; unchanged. No schema/runtime/catalog changes or new tests/CI render request in this checkpoint.
