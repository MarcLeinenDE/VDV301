# TSM-003 — stale V2.2 management response diagram

Date 2026-11-28. Pending full gate and terminal handoff. Frozen ID TSM-003. confirmed_pdf_defect/confirmed, error_with_advisory, reviewed_not_implemented.

## Original body and disproof

V2.1 (05/2018) printed p30 §5.5.3.2 response prose, declaration and lower flat diagram agree with historical shared flat TSI type (seven fields, CoachType and CoupledSide optional). Historical cardinality limitation TSI-001 and global name TSM-001 remain distinct. V2.2 (08/2019) printed p31 same section: prose correctly references GetTrainSetCompositionResponseStructure of TSI and embedded declaration correctly names TrainSetManagementService.GetTrainSetCompositionResponse. Lower diagram retains old flat fields instead of SingleCoach. V2.2 pp24–25 §4.5.1.2 correctly depict shared type, SingleCoach 1..unbounded of type SingleCoachInATrainSet, seven fields inside each coach. Printed p51 §11.1.2 DE/EN documents multi-coach correction in TSI and TSM root rename; does not assert lower TSM diagram itself fixed. Shared EN body, bilingual correction history.

Exact TSM V2.2 line44 global root binds same TSI response type; TSI V2.2 lines37–41 repeated SingleCoach and lines42–64 inner type; historical TSI V2.1 lines37–59 flat. Local group name mismatch separate TSM-002. V2.1 predecessor not affected by this diagram mismatch; V2.2 first/last available affected dedicated version, identical official 2.3 closure; previous TSM-002 catalogue/predecessor tree checks reused, no new later correction established.

## Source and executable evidence

EV160 source ZIP 10336466475 SHA256 30089b9d4f2c86dd57f8bb184844a428ee08e91b0d327517c84f6689ea231bfb independently verified; both PDF bytes/sizes match pins: V2.1 1708401 bytes SHA256 8eb53f2e960d125382e22d9c58dff8685c041001cf39a87ed4d12bb266bbe12e; V2.2 1744296 bytes SHA256 c1946694a1809933a9a4a23adff1c551effdb0a2fbc6a7f7f68faec0b0c7bd6e. Fresh local 180dpi renders visually inspected: V2.1 p30 SHA256 556e02f6d58a62b1e720f9c0558bc7ad7b35aa36099aefea152f1aa2a7b59f19; V2.2 p25 904f17a8c966eb3b4e1ae9dfbbcfe99ed66bc611deb967d3dcdb3f2377454360, p31 e0d61d6533ac27196783e163d29059bb5f3d09474aa87254366e426b8906a041, p51 e601817129376a6622a4872754116bdc50ec5bf055a3cf9fd4ebaf2ae97da8d1. V2.2 p24 web screenshot inspected; local render hash 4debc64abd86b106f37fc9a29f95d0be984481af203c7e032e20d177f2d69155. Other web screenshots cache-missed; no fresh raw PDF download.

Eight exact closure blobs independently matched selected branch and official 2.1/2.2 tags; official 2.3 four-file closure identical to V2.2. Exact identities previously recorded TSM-002 and checked again. EV162 archive 10339282538 SHA256 8083d5badea1af9922302b202f06c33f4961d53878dfbc5d84324a4e4d65a4a0 independently rehashed; archived EV109 historical flat and EV104 corrected global controls read. Latest audit archive 15282697343 rehashed, existing EV109 targeted boundary regression retained.

New EV109 regression adds 26 assertions: six positive historical/decisive-failure/wrapped checks and twenty normative-result/discriminator checks for ten counterexamples. Test-only discriminator models proposed narrow guard; not SDK implementation. Historical-root validation only in test; no production rewrite or automatic wrapper insertion. No historical gate replay.

## SDK

TSM-003 confirmed_pdf_defect, error_with_advisory, reviewed_not_implemented. V2.1 diagram agrees with historical flat XSD; V2.2 p31 lower diagram stale while declaration/prose and pp24–25 TSI structure correct. Only exact V2.2 global TSM corrected response with otherwise valid historical single flat record and decisive unexpected direct field expecting SingleCoach; no wrong-root/local-group/TSI or malformed payload advisory. V2.2 affected profile retained in tag 2.3. No XSD mutation, runtime implementation, automatic wrapper or live test.

165/192 locator/body/boundary slots pending gate, 27 remaining. Next TVS-001 only after full and final gates and reviewed memory milestone.
