# Source locator review — TVS-002 (in progress)

Date: 2026-11-28. Parent d271542d998ce7836071ae34baee804676996f3a. TVS-001 final gates 46197541425 / 46197541437 SUCCESS, ai-mem PR 418 merged. Canonical progress 166/192, first missing TVS-002.

## Preliminary exact XSD evidence
Official tags VDV-301-2.1 (service f6497e6469b82ee19b185c4de749d13a7ca60bed, Enums V1.0 a9bea5bc73003ed91ded8519db06c32c4067831d), VDV-301-2.2 and separately VDV-301-2.3 (V2.2 service 5a4be2b2ba66860f035777ec0458dba0790880e1, Enums V2.2 2a23b512379b18e8f122ac1272cef8229fb86283) retrieved. Candidate V2.4 service 34b18b8c874e325dd923b366a72bb0ebee32e59e, Enums V2.4 2afed8cf23afa91db92b0f043cc5b4ad428b0f25; upstream master service 291f41518fd48cd9dcc9f285cf9b5fec7dd72159. RouteDeviation declaration is RouteDeviationEnumeration minOccurs=0 in every service (V2.1/V2.2 line 77; V2.4 line 92). Exact deviation values onroute/offroute/unknown. V1.0 enum contains no RouteDirectionEnumeration; V2.2 and candidate V2.4 contain distinct direction type Forward/Backward/Clockwise/Counterclockwise/Other. Prior TVS-001 closure, release-tag and catalogue checks reused; no new official V2.4 authority. Semantic registry 859ee2c886b787c587772151747a4eb276c08e75: confirmed_pdf_defect, error_with_advisory. Runtime trigger currently requires membership of RouteDirectionEnumeration; V2.1 selected closure lacks this type. Must explicitly decide fail-closed advisory applicability rather than silently importing later values. No change yet.

## PDF review
V2.4 live visible page 16 §3.10.2 Table 8: RouteDeviation 0:1, RouteDirectionEnumeration, deviation meaning, Common chapter 3.20 reference; separate MovingDirectionForward row. V2.1–V2.3 screenshot cache miss. Previous TVS-001 exact renders omitted page 16; request fresh byte-pinned page 16 of each edition via existing renderer; no original-body credit until verified and visibly inspected. Historical EV112–115 results not a fresh full-body test. Need full VehicleData payload controls, all valid/invalid enum values, omission, unrelated errors, diagnostic specificity, source/body/boundary registry and final gates.

Requested TVS_V2.1 p16, pin 676c05d7615f2f2ce95ec4eb085428cb0c970a4226809566e8968200df69988d (752652 bytes), parent d271542d998ce7836071ae34baee804676996f3a. Pending visual verification.

Requested TVS_V2.2 p16, pin 1915a1b12c24386e9a8ab5638fd88af6a442b5e42586b7b2d48f03e9a4205083 (785931 bytes), parent 2ca6650c44850b6f69d92c6502b2168c7300d9be. Pending visual verification.

Requested TVS_V2.3 p16, pin 74d9fd279e13f2661be24319c414ef9128b61c8fc6f30ea62b63f92f94ddbff4 (404383 bytes), parent e45d6bf0ed3fed05dc56066fe782e1dddb1dc6c1. Pending visual verification.

Requested TVS_V2.4 p16, pin e7caca3de444b3eca15d539572cd4b896e56e5bb608b4827211b51be0ad56c51 (864860 bytes), parent 100cec264a1c1ddd333f9ca8a18c71c8d3d2b044. Pending visual verification.

## Pinned visual evidence completed
All four fresh fallback jobs completed SUCCESS. Independent ZIP SHA256/CRC, pinned PDF identity (source hash and size), page PNG SHA256 and byte count verified locally. Relevant body area of page 16 in every edition visibly inspected, not TOC. All four show actual §3.10.2 Table 8 Description of TicketValidationService.VehicleData: optional RouteDeviation, incorrectly typed RouteDirectionEnumeration, deviation meaning, Common chapter 3.20; distinct MovingDirectionForward row. Table 7 establishes the GetVehicleDataResponse parent. Bilingual publications share English technical body; no independent German table inferred.
| Version | Run | Artifact | ZIP SHA256 | Page 16 PNG SHA256 |
|---|---|---|---|---|
| V2.1 | 46198122520 | 15283744346 | 939d0c94a85d3ff7784a2703792766c72be679ea0df00eb37b3e6d3923621b11 | b3036cf2ad7e1e1c709ec7124856eaf6d93a2a955f88e35495f60763c117ec31 |
| V2.2 | 46198132408 | 15283624621 | a40cabbc5a26aac7b983b535c157317323a523627a2ae8a2f33901d88b8dfa83 | e8879e9efbf86d2eb5bdf4cd2c4d7c7980eb7bd008c797d0a812367dacc93b10 |
| V2.3 | 46198144492 | 15284114435 | 7398a7117577ae8827028de36792c9e3bb3fc88ec7185bc074a441fc18f27ad8 | 07b6308a0e69b22737155bbfc7fa32c18cfa4c5f8b0174779d35bb09026044e3 |
| V2.4 | 46198153744 | 15284069692 | 2b3df15510d2576d8a01b5853c6253a5ab77ce0a1f07b5cfec1f5202938839a1 | 8db921b12ec7974db4f8973e1e64186b9f08ee939349e8a485e90075c834f521 |
Historical EV112/113/114/115 jobs 33249561880/33257767942/33264437557/33265239836 verified SUCCESS; no old run replay claimed. TVS-001 catalogue and exact dependency boundary reused: earliest available dedicated V2.1, latest V2.4, no later dedicated correction; no official V2.4 tag and incomplete upstream dependency family. Prior V2.1/V2.2/V2.3 exact Common hashes retained, selected candidate V2.4 not official.

## Targeted test design (execution pending)
Full GetVehicleDataResponse controls across exact selected families, including candidate V2.3-named file separately from official V2.3 route (same official V2.2 lane). Strict value sets, valid omission and three deviation values, five direction tokens, arbitrary/case/empty values, unrelated structure and missing mandatory fields, wrong root and error choice. Narrow test-only diagnostic predicate requires selected family containing exact wrong enum, sole decisive enum error at exact VehicleData.RouteDeviation path and offending value in direction but not deviation. V2.1 lacks wrong enum, so no value-specific runtime advisory (documentation finding remains); no import from later profiles. No XSD or runtime change. Canonical registry synchronization pending successful execution and review.
