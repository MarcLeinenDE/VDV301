# Phase C — CIS V2.0 independent Base V2.0/V2.1 transport and architecture review

2026-12-07. PHASE-C-CIS-V20-TRANSFER-24. Parent 3afa1b446efb479bb07fead87698b134f23c9e5a. Handoff47826141649 SUCCESS.

## Independent archive verification

Five archives reacquired and locally checked against prior independently recorded exact sizes and SHA256, ZIP CRC, exact manifest source pin, page sets and all PNG hashes/size/dimensions/full decode:
- 16025190365: 1899225 bytes, 1ca13b43668c6c6b73d7ce0d8fa4933b78614593133091fabb51fc55ab51e307, Base2.0 pp41–48,57–59 (11).
- 16022563629: 2346923 bytes, d06639b6faa161b12b7ccf9a3c467c7c2a73c9867fc4a5d4cdc14d18df710e7e, Base2.0 pp49–51,60–65,73–75 (12).
- 16025609832: 4280973 bytes, 17b21f43ce43bd676485c5ba43329525520cecbe2101bef57d8915dceaf26dec, Base2.1 pp41–52,59–67,75–76 (23).
- 16000190115: 3944770 bytes, 56ea004bb5ee82b7baab4f6ce17747ec1de818ed9d392749a526a9a28619b9ab, Base2.0 pp52–56,66–72,76–80,101–102 (19, already counted).
- 16000203032: 4093947 bytes, de597e1c4721b87fd04b6d0579301ce63640079ca19e02c7f9da6598e58cc675, Base2.1 pp53–58,68–74,77–81,114–115 (20, already counted).
Manifest Base2.0 fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 /2374295 bytes /115 pages; Base2.1 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a /2671005 bytes /130 pages; both pin33752224704,160dpi. Actual visual reads Base2.0 pp41–51,54–80 (38 new), Base2.1 pp41–52,55–81 (39 new). Previous four pages Base2.0 pp52–53, Base2.1 pp53–54 already counted, hence full contiguous visual coverage41–80 and41–81 respectively. CIS p9 reread, not counted again. Base2.0 pp101–102 and Base2.1 pp114–115 technical only. Cumulative10 distinct archives,149 technical PNG entries (103+46),127 distinct actual source-page pairs (50+77). No raw PDF rehashed locally. One local image-pair generation path concatenation error corrected before actual visual review; source bytes unaffected.

## Actual independent Base body comparison

|Topic|Base2.0 actual page/section|Base2.1 actual page/section|Consequence|
|---|---|---|---|
|HTTP transport|41–42 §§4.1.1.1–2|41–43 §§4.1.1–4.1.1.2|Data supplied POST, no data GET, all Get GET; CIS8 GET,16 lifecycle POST,1 parameterized Retrieve POST. No automatic probe implication.|
|Get and subscription behavior|45–47 §§4.1.2.1.2–4|46–48 same|Current valid data, avoid repetitive Get polling by subscribing, notify on change; termination operation. No exact callback root, ACK, heartbeat or named CIS minimum.|
|Retrieve|47–48 §4.1.2.1.5|48–49 same|Specific parameter-selected data, no subscription planned; generic no-parameter list statement does not waive two mandatory CIS request fields.|
|Group convention/Get vs Retrieve|52–53 §§4.1.3–4.1.4 (prior checkpoint)|53–54 same (prior checkpoint)|Three direct same-data clauses; independent applicability and observed support remain separate.|
|Service states|54–55 §4.3.1|55–56 same|Running requires valid data provision and publication, standby unpublished; dependency/timeout state not proof of named endpoint support.|
|Errors|55–56 §4.3.2|56–57 same|Wrong address HTTP404 example; faulty request XML free-text error; syntactically valid response for missing data with wrapper error indication. Not universal unsupported matcher or callback acknowledgement.|
|Data structure conventions|56–57 §4.4|57–58 same|Specific request/response names and exclusive data/error choice. Not obligation, root adapter, alias or callback ACK.|
|Configuration|58–59 §5.1.1|59–60 same|Which device, service and version configured; example CIS1.0 OBU1. Missing configured services affect intended functionality; explicit per-device DMS requirement not CIS.|
|Functional uniqueness|59–61 §5.1.2|60–62 same|One service per function, explicit permitted parallel CIS1.0/2.0 fulfilling different tasks, distinct ports or paths; SMS exception not CIS.|
|Consumer dependencies|61–62 §5.1.3|62–63 same|Application knows service name/version and selects matching DNS-SD; display example retrieves/displays CIS2.0 data, no named operation or universal client invocation duty.|
|Service identity|62–66 §5.1.4|63–67 same|Functional name/version/device type/ID; technical DNS/IP/name/port/optional path. _ibisip_http CIS; parallel versions distinct ports/paths; port34567 and /1.0/, /2.0/ examples not defaults.|
|Startup|67–72 §5.2–5.2.2.1|68–73 same|Static immutable assignment may omit SMS/SDS; central startup DMS each device, SDS/SMS singleton, not CIS. Configured functional services started through DMS StartService. Missing configured services recorded, not endpoint verdict.|
|Publication and consumption|72–74 §5.2.2.2–3|73–75 same|DNS-SD service/version/protocol/host/port/path; consumers set relevant queries or desired subscriptions; change-only liveness recommendation current system status, no CIS heartbeat. Display CIS2.0 example does not name AllData.|
|Startup example|74–80 §5.3 Figs5/6|75–81 same|Named DMS/SDS/SMS calls, other services X/Y; no CIS operation minimum.|

List and DMS control conventions in remaining pages explicitly not CIS operations. Both editions relevant architecture and HTTP behavior agree in reviewed body, not a claim of whole-document equivalence.

## AllData active disproof, preliminary result

Actual CIS2.0 p9 §1.2 reread: uses GetAllData/SubscribeAllData to provide all currently available information and best consistency; in many cases provision of this one operation is sufficient for all vehicle devices; other operations allow partial amounts, particularly lower-performing devices. This is stronger positive functional evidence than an inventory row; retain verbatim semantics in source review. No explicit optional marking for other families; 'sufficient in many cases' does not authorize omission of partial-data operations. Slash plus singular 'one operation' does not distinguish an individually mandatory Get from Subscribe or disjunctive family requirement. The Base architecture's passenger display example explicitly needs CIS2.0 retrieval/display but does not choose named method/data family, and provider role/configuration/availability do not alone prove specific method support. No independent unconditional GetAllData baseline established by reviewed sections. Do not equate absence of explicit 'must' with proof of absence of obligations; evaluate actual reading conventions §6 and other applicable role/publication context before final decision. Preserve positive full-data behavior, not an unconditional optional classification or manufacturer failure. Existing shared conditional group model remains separate; no standalone condition based on observed peer support.

## Remaining source boundaries and next request

The actual CIS p12 §1.3 references Base section6, p22 bibliography names V1.0, unspecified Common edition. Base2.0 02/2018 and Base2.1 07/2018 actual body comparison supports common clauses, not automatic exclusive edition selection. Need direct actual chapter6 reading conventions and discovery chapter3; request Base2.0 physical pp3–8,28–40,81–88 (27 pages), use actual TOC/navigation to confirm/adjust further source coverage. Then equivalent Base2.1 relevant actual pages and independent historical Base1.0 reference comparison if material. No final duty classification yet. Prior 25 service ops and selected Common review complete. Accepted14/39,266/232/163/103,59 groups,192 IDs,0 automatic probes unchanged. No catalog/SDK/XSD/registry/runtime/live changes, no new XML instance tests. Full gates and checked ai-mem milestone after transfer.
