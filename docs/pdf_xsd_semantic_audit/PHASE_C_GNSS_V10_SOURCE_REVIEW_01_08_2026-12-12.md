# Phase C — GNSS V1.0 original service body and initial dependency review

2026-12-12; PHASE-C-LOCATION-V10-TRANSFER-31. Parent 0c438f5feea27058818f8b32f0ed1838e76feb8c; render48905051674 and handoff48905051709 SUCCESS on exact parent.

## Exact archive verification

Five archives downloaded in this block and two retained general-source archives independently rehashed. All seven CRC clean; all 122 manifest-listed PNG hashes, byte sizes, dimensions and full pixel decodes verified. This is archive integrity, not a claim of 122 new visual body reviews. Exact visual pages below. PDF source SHA/size from verified runner manifests, not locally computed over raw PDFs.

| Archive | Artifact | ZIP bytes | ZIP SHA256 | Actual PNGs |
|---|---:|---:|---|---|
| GNSS DE | 16585029568 | 714306 | 8010b62c5d0ca4e929199f751da1fd9387d0f07f0536c423f85f69a72e62eb46 | 1–8 |
| EN service | 15196079487 | 288968 | 4f155f21baf073d7ca647d6fa252c0bb02abd1a98a178b106d0f946e51925b6e | 70 |
| Common first | 16342363242 | 3176245 | ec56f7d4c3290cb2848d7f016d2f44b25fc6fcf4286f312e222de85bc37d5f0c | 1–20 |
| Common tail | 16362474663 | 1926291 | 0c0868950ed08c882ae3e300cfcab422e350607c862a25d3df61284250afae58 | 21–36 |
| EN Common | 16366821088 | 3778883 | 915dd238d7f872ef2c7a28e3d3a9647e82681417b1ba7bff122d82a3138b536d | 96–113 |
| DE general | 16341449935 | 5865397 | 6892104710f9a34884546e307d6c08ea7de84f82c85feca0fa287da39df6ef71 | 18–48 |
| EN general | 16341945929 | 6346023 | 07cbbd1f4c2eda2e91e532776f4ed80ffb1df134fa92ce486fc4e88754b7e2a4 | 18–45 |

GNSS source e6a19a333a6c149a2d4b726a189acf16a9891d85dd28a7c5b008cdf254b631f5,449287 bytes,11 physical pages, render160dpi; DE p7 PNG9256586c86e0cea1a627ed4112e5a715c0d539403d557b36077a1601661d9725,254557 bytes. EN aggregate e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7,2403598 bytes,135 physical pages. Common a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf,892769 bytes,36 pages. DE general2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75,1790447 bytes,86 pages. All match registered pins.

## Original service body and all fourteen fields

Fresh visible DE pp1–6 overview: cover 301-2-5 July2016, p2 blank, p3 attribution, p4 separation from January2014 aggregate, p5 TOC, p6 history dated 11.03.2016 unspecified spelling corrections. No named HDOP correction, no inferred schema erratum. DE p7 full body §1.1 and §1.2 Table1; EN p70 full body §9.5 (printed heading mixes German Dienst with service name) Table48. Both describe physical locating by coordinates, intentional decomposition of NMEA telegram into values instead of embedding raw NMEA XML, and UDP due to periodic acquisition. All 14 rows visible, no deletion/strikeout marks observed. Both use direct GNSSLocationService.Data. No addressed operation table or HTTP Get/Subscribe/Unsubscribe. DE p8 five references CEN/TS13149-7/-8, VDV301-1/301-2/301-2-1; no edition on VDV references. Remaining DE9–11 requested. EN historical translation compared independently; later Common publication not executable replacement.

| Ordered field (selected XSD spelling) | XSD type | PDF/XSD multiplicity | Documentary meaning / boundary |
|---|---|---|---|
| latitude | GNSSCoordinateStructure | 1:1 | geographical latitude, Common coordinate structure |
| longitude | GNSSCoordinateStructure | 1:1 | geographical longitude, Common coordinate structure |
| altitude | IBIS-IP.double | 0:1 | height above sea level / NN, unit not explicitly stated in these two tables |
| time | IBIS-IP.time | 0:1 | time, no new GNSS-specific UTC requirement inferred from row |
| date | IBIS-IP.date | 0:1 | date, separate optional member |
| SpeedOverGround | IBIS-IP.double | 0:1 | GNSS-derived speed, no explicit unit in either service table |
| SignalQuality | GNSSQualityEnumeration | 0:1 | direct enumeration value, not IBIS-IP wrapper |
| NumberOfSatellites | IBIS-IP.int | 0:1 | DE describes available for calculation, EN used in calculation; preserve wording difference, no exact count algorithm or new constraint inferred |
| HoriziontalDilutionOfPrecision | IBIS-IP.double | 0:1 | both PDFs HorizontalDilutionOfPrecision; horizontal precision, existing LS-001 |
| VerticalDilutionOfPrecision | IBIS-IP.double | 0:1 | vertical precision |
| TrackDegreeTrue | IBIS-IP.double | 0:1 | course relative to true north |
| TrackDegreeMagnetic | IBIS-IP.double | 0:1 | course relative to magnetic north |
| GNSSType | GNSSTypeEnumeration | 1:1 | system used, direct enumeration |
| GNSSCoordinateSystem | GNSSCoordinateSystemEnumeration | 0:1 | reference coordinate system, direct enumeration, no default inferred |

Actual ordered XSD members and both documentary rows match type context/cardinality (3 required,11 optional), except existing HDOP name. English HDOP hyphen is line-wrap, not literal hyphen; DE wraps without hyphen. No new LS-001 credit. Optional HDOP absent is not a failure. No alias, normalization, waiver or blame attribution. Prior EV-153 evidence remains intact; no new XML run. Do not equate Common GNSSPoint (capitalized Latitude/Longitude) with service-local lower-case latitude/longitude.

## Exact Common dependencies and existing findings

Fresh original Common p14 §1.29 T29 and EN p102 §10.29 T153: Degree1:1 IBIS-IP.double (degree), Direction1:1 IBIS-IP.string (geographic direction). Exact Common blob194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c reread: GNSSCoordinateStructure sequence Degree then Direction. No XSD direction enum, coordinate range or numerical semantic bounds; not a claim arbitrary directions are valid geographically. No WGS84 default inferred. EN p111 §§11.4/11.6/11.8 T189/191/193 and p112 §§11.13/11.14 T198/199 freshly seen: date,double,int,string,time wrappers require Value and optional ErrorCode. Exact Common declarations agree, primitive types date,double,int,string,time respectively; required coordinate members cannot be replaced by error alone. Service direct enums do not carry that wrapper. Common p26 §2.9 T70 shows all seven existing exact error values.

Fresh Common p26 §2.11 T72: nine coordinate-system values CH1903, ETSR89, IERS, NAD27, NAD83, WGS84, WGS72, SGS85, P90 match selected Enum V1.0 literally; singular heading but plural table name/caption GNSSCoordinateSystemsEnumeration is existing DRCOM10-007 (documentation only, no type alias). Common p27 §2.12 T73 quality five values dGPS, Estimated, GPS, NotValid, Unknown agree; existing DRCOM10-007 prose typo. Common p27 §2.13 T74 type eight values differ solely on Other (PDF) vs other (selected XSD), existing CE-007. Preserve lower-case other; no new finding, no invented alias, optional/mandatory status independent. Reopened actual canonical semantic/source locator records CE-007, DRCOM10-007, LS-001 and LS-003; no changed finding count or runtime activation. Enum set count and exact historical tags from authority preparation; EN aggregate §12.11–12.13 bodies lie beyond current EN96–113 archive and require exact additional rendering before final normative review. No fresh visual EN enum credit yet. Preserve older Common V1.0 review's internal 1.1 publication history as contextual. Unit/time interpretations beyond these row descriptions remain unresolved pending general-source review; no extrapolated fixed speed unit, coordinate conversion, UTC, numeric range, or satellite count rule.

## UDP scope and next work

Fresh DE21–22 §§2.3.1/2.4 and DE36 §4.2, EN37 §6.2 confirm cyclic GNSS coordinate example, interval chosen by functional/technical requirements, avoid under1s not a fixed cycle, and explicit absence of service/individual operation addressing. Applicable provider publishes multicast, receiver joins multicast group, system management startup; no IBIS-IP subscription, request/response, ACK, heartbeat or timeout verdict inferred. Prior DLS general DNS-SD, configuration/state, typed error reviews reusable at same exact pinned general V1.0 sources (DLS module preparation report reopened); no new visual credit for their other pages in this block. Proposed same distinct documented UDP N/A inventory with zero addressed operations and one datagram, not inherited DLS payload semantics or universal installation duty. Need DE9–11 tail and EN original enum body plus additional relevant general/units/time check before strict GNSS standalone module. No new finding or executable test credit, no XSD/runtime/live change, no ai-mem update. Accepted21/39,380 recorded/337 reviewed/163 terminal/217 unresolved,86 groups,17 exclusions,5+2 unpaired Gets,1 documented UDP N/A,0 probes, historical192, supplement7(6 executable/1 context)/0 implemented,77/115/0 runtime unchanged.
