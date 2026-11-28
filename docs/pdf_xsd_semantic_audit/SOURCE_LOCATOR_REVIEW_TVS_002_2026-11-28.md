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
