# Phase C — Common unsignedInt ErrorCode multiplicity evidence preparation

2026-12-11. Parent c8f17072e21560eaa94a8b5e359c48efb87f20f8, final DRCOM10-008 handoff48735225804 SUCCESS; ai-mem F-20261211-001 PR1048 merged550a71f. Candidate COMMON-UNSIGNEDINT-ERRORCODE, no ID or final classification yet.

## Original-body evidence

Downloaded/reused exact archives, independently checked SHA256 and CRC; target PNG sizes/hash/dimensions/full decode verified and actual images opened. Raw PDF bytes verified by historical pinned renderer, not rehashed locally. Target rows active, no visible deletion marks.

|Source|Archive / SHA256|Actual target / PNG SHA256|ErrorCode|
|---|---|---|---|
|EN Jan2014|16366821088 /915dd238d7f872ef2c7a28e3d3a9647e82681417b1ba7bff122d82a3138b536d|p112 §11.15 T200 c3bb3dafcf39a3494a3890a889cf9295a35423998f81e59a4a41c113643b4a87|0:*|
|DE July2016|16365799061 /c370e370fa8c49fefc4be687493af66411a7cde51e20aaa82c116f841759b2|p73 §8.15 T50 365e7dd03ac48d44249d2b940e6dd5723d4f2e9c795a8d18b171d9b633d892da|0:1|
|Common V2.0|16061307452 /89070ede92ebd9fc691b2ea60811ca89302126e0a2d4e1d52c0b9572c9bfe377|p12 §1.15 T15 1374b5c6e172c691859448c3e9f3b07c7eabaca5aad6cf64b17afc9f3b13fe0a|0:1|
|Common V2.2|16105513914 /004196c7ec100f4c0d50416a27ee9ce2a344d2bed73447d1aa0a7b1a56f1934a|p12 §1.15 T15 975b0c2c7d0ea38d05329a49cb7dd8469545190887598c760f230683d531e26b|0:1|
|Common V2.3|16120243984 /3a96418c0b21914d682a1f16643036b7d5e60020a30d553ea216a960cb83dcb4|p12 §1.15 T15 2fcf84a378a5c5776de615793218103359bb3f1785398e902f1d33410899bf8b|0:1|
|Common V2.4|16283542720 /373fad6c00818a6d776f5c10cf3b08e7d7563ff4bd501812a79ee5e59f0bd612|p14 §1.15 T15 0a2b3f8c7d5605271fad5dbf956403457ee49b0d95cfb3daec6a06177d1f3b60|0:1|

Six target pages + two adjacent pages (V2.0 p13, V2.4 p13) and May2017 TOC pp5–6 actually opened; 10 total visual pages, no exhaustive new whole-document audit. May2017 archive16342363242 SHA256 ec56f7d4c3290cb2848d7f016d2f44b25fc6fcf4286f312e222de85bc37d5f0c, p5 cb7caff789f51110a92f615c82abbbf72a569c800b44772f6e88ea8365039a56 and p6 3265c90648afb7bddd3df57af1d000004358f70b3ef8451cfad8f090958c2dc5. TOC only corroborates prior complete pinned 36-page Common review: no standalone special datatype definitions; no fabricated correction from missing table. Earlier DE2014 aggregate remains unavailable; July2016 DE includes a comparable actual wrapper table even though document scope differs. No claim independent contemporaneous language-specific releases. EN adjacent wrappers on same p112 all0:1. V2.1 older artifact9758203545 unavailable (404); available archives15935163567 and13230290899 do not include p12. Request exact-pin COMMON_V2.1 p12; pin a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32,1274051 bytes,48 pages. Do not infer target from table index.

## Selected XSD and dedup

Fresh six Common files at parent, exact blobs recorded in focused validator. V1.0 wrapper lines843–848 (ErrorCode line846), V2.0 854–859, V2.1 853–858, V2.2 862–867, V2.3 942–947, V2.4 994–999. All exact declarations required Value xs:unsignedInt and optional single ErrorCodeEnumeration (implicit maxOccurs1). Exact includes verified; V2.3 uses Enum V2.2, V2.4 candidate only. V1.0 Common and Enum at upstream VDV-301-1.0 and VDV-301-2.0 freshly fetched, both pairs byte-identical by blob with selected official branch files. Remaining upstream identities from previous TimetableDelay review; do not promote candidate. Screening semantic, supplemental, source locator and deep-read findings returned no equivalent unsignedInt/cardinality issue. Bounded screening; final dedup and source attribution pending. Distinct from DRCOM20-001 nested primitive issue and DRCOM10-008 unit mismatch.

## Focused executable controls

New tools/validate_common_unsignedint_errorcode.py copies exact byte-checked Common/Enum closures to temp dir, compiles synthetic test-only root without modifying official XSD. Three cases per each of six versions (no code, one valid code, two distinct valid codes), additional V1.0 controls for same-code repeat, unsigned maximum, negative/overflow, enum validity, mandatory Value and ordering. Three V1.0 paired positive/negative real member contexts CardApplInformations.CardApplInformationLength, CardTicketData.CardTicketDataLength, GlobalCardStatus.GlobalCardStausID (exact existing spelling); only synthetic roots. 31 cases expected (16 valid,15 invalid), repeated-code invalid must report single matching content rejection. No live calls, no production roots, no test execution claimed until CI logs. Full schema workflow adds focused step and path trigger, existing gates unchanged. Request V2.1 render in same atomic intermediate commit. No finding registry or Memory changes. On success verify exact render archive/actual p12, all focused/full logs, finalize independent disposition with narrow EN historical source, no XSD waiver. Preserve historical192, supplement6 (5 executable/1 context),0 implemented, active consumption false,18/39,350/307/163/187,83 groups,17 exclusions,5+2 unpaired Gets,77/115/0 runtime,0 probes.
