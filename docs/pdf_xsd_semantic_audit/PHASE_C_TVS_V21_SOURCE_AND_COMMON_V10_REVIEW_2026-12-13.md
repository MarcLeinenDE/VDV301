# Phase C — TicketValidationService V2.1: remaining original source and cited Common 05/2017 comparison

2026-12-13; PHASE-C-TVS-V21-TRANSFER-36; parent b7ee528427c319d0947843a0710a707f74a4edab. Render49123782410 and handoff49123782370 SUCCESS directly verified for exact parent.

## Actual TVS archive

Downloaded actual artifact16679914290, 1472910 bytes, SHA256 112ebb9cb66b3c34e17315f5c0cae114be78ee5e68b7a8a9fcfbb6c8a823e7fe equals GitHub digest; 15 ZIP entries CRC clean. Manifest TVS_V2.1, official URL, source SHA256 676c05d7615f2f2ce95ec4eb085428cb0c970a4226809566e8968200df69988d,752652 bytes,pin33248946083,21 physical pages,160dpi. All13 PNGs9–21 independently checked size/hash/dimensions1324x1871 and fully decoded; all13 actually opened (six paired images and p21 individually). Raw PDF verified by pinned runner, not independently downloaded locally. Displayed-scale visual inspection, not character-by-character certification. No material deletion marks observed at reviewed TVS rows. Cumulative actual TVS visual coverage21/21 with prior report. No new historical finding body credit.

PNG SHA256:
9 e14c3b9a886c153e6f5c93be0a9ca6b521528919071101b67ba992a544f7901c
10 415cecca6689e18dd4c61228de31a3268fe06d78e6039e330621c88251e4eb82
11 f19d9d7c9e3ef20247f5115314160fd5319bc417ea38150a020eabee99d318bd
12 c447fc96cf391e8d841e21806bd54d4b3080f4f99c50b5f059a846f77ca9381c
13 554595f729baaebb808eaf5567be6659e3372ef31c78fd7ed0d825900a74f363
14 61309008ea12024451f6f679ef2aa1ed1d758542152c749ad2d85e0d9bffbcfb
15 4b1d5e77d76534c51c3f30163aff7cf6cf373a6c43e7dac5f5d508e91b5d3130
16 b3036cf2ad7e1e1c709ec7124856eaf6d93a2a955f88e35495f60763c117ec31
17 599b5aabcc7c4194a065a8428d42760695d6661b57da5088be7c9acd6ff128e3
18 eaebec2cc9a99e70a3209b1079fc7cc9bbfbcfdee682ad5a26cb8270562e54e1
19 f088168bb112f8fa524589b05c4b8306a47894a8ec69b8e1ef4837f04c33b7f1
20 a78fffcca438f58834c55c38eda38e52e438c9fcbab1ef4b9af80136096e7e7d
21 0585ad5f51200edf8e08873a762ef6206a504ed6182930a0d378abd1b6f9cadb

## Actual original TVS body and operation contexts

Printed p9 §1 English confirms functional requirements from German p8. pp10/12 §2.1 each validator must offer DMS, unique device ID for multiple validators, manufacturer parameter files/coded plug or SetDeviceConfiguration as setup methods; this is not a TVS operation or blanket TVS deployment obligation per validator. pp10/12 §2.2 DNS-SD discovery and HTTP access; stop changes and ticket checks transmit data; actual German and English bullet sets both contain exactly13 formal operation identifiers (order differs). No explicit optionality marks. pp11/12–13 §2.3 project-dependent printing requirements; minimal example uses stop, zone, date/time, two subscriptions (literal truncated SubscribeCurrentStop and SubscribeRazzia) and separate TimeService. Startup printing locked until initial data, Razzia notification changes consumer print lock; example not unconditional mandate for every operation or physical test permission. No separate diagram on these pages; prose functional sequence. p14 §3 expressly selects corresponding XSD as master for mismatches. Shared English technical body pp14–17, no separate DE technical tables. Exact selected service XSD f6497e6469b82ee19b185c4de749d13a7ca60bed and Common/Enums V1.0 blobs reread.

| Formal operation | Actual detail locator | Structural context |
| --- | --- | --- |
| GetCurrentStopPoint | p14 §§3.1–3.1.2 Tables1–2 | bodyless Get; global GetCurrentStopPointResponse; exclusive CurrentStopPointData or OperationErrorMessage; TimeStamp and CurrentStopPoint required; CurrentTripRef optional |
| SubscribeCurrentStopPoint | p14 §3.2 | reference (2) §2.54; generic subscription, no service-specific request/response declaration |
| UnsubscribeCurrentStopPoint | p14 §3.3 | reference (2) §2.60; generic termination, no service-specific declaration |
| GetRazzia | pp14–15 §§3.4–3.4.2 Tables3–4 | bodyless Get; global GetRazziaResponse; RazziaData or OperationErrorMessage; TimeStamp and RazziaState required |
| SubscribeRazzia | p15 §3.5 | same §2.54 generic reference |
| UnsubscribeRazzia | p15 §3.6 | same §2.60 generic reference |
| GetCurrentLine | p15 §§3.7–3.7.2 Tables5–6 | bodyless Get; global GetCurrentLineResponse; CurrentLineData or OperationErrorMessage; TimeStamp/CurrentLine required |
| SubscribeCurrentLine | p16 §3.8 | same §2.54 generic reference |
| UnsubscribeCurrentLine | p16 §3.9 | same §2.60 generic reference |
| GetVehicleData | p16 §§3.10–3.10.2 Tables7–8 | bodyless Get; global GetVehicleDataResponse; VehicleData or OperationErrorMessage; TimeStamp/VehicleRef required, RouteDeviation/DoorOpenState/MovingDirectionForward/VehicleMode/DriverNumber optional |
| SubscribeVehicleData | p16 §3.11 | same §2.54 generic reference |
| UnsubscribeVehicleData | p17 §3.12 | same §2.60 generic reference |
| RetrieveTripData | p17 §§3.13–3.13.2 Tables9–11 | global RetrieveTripDataRequest mandatory TripRef; global RetrieveTripDataResponse TripData or OperationErrorMessage; TimeStamp/TripInformation required |

13 documented operation concepts, 4 complete triplets and separate Retrieve, six service-global roots; all four Get request paragraphs explicitly no request structure. Other methods to be grounded by historical general conventions (expected 4 GET/9 POST, not final classification). No Get request root, local or global Subscribe/Unsubscribe service root in selected TVS group; generic Common types exist but no global wire declaration inferred. No service callback XML ACK or Heartbeat member inferred. Razzia Get is data retrieval, not SetRazzia; no permission to lock/unlock consumer or live subscriptions. RetrieveTripData p10/p12 overview describes trip data defined for a stop, actual p17 required TripRef selects trip. Record overview/detail wording for later context/disproof; not an invented StopRef request or new finding. No independent MANDATORY/OPTIONAL decisions yet; functional output must not turn optional XML members into required ones (e.g. FareZone, MovingDirectionForward, LineNumber).

## Historical findings reconciled, no new IDs

Fresh semantic-registry read of all seven TVS IDs. DRTVS21-001 p14 T2 IBIS-IP.NMToken vs exact NMTOKEN (T9 correct control), DRTVS21-002 p15 T5 missing separator in shortened type label vs T6 dotted control, DRTVS21-003 p11/p13 truncated SubscribeCurrentStop vs p10/p12/p14 correct formal name, DRTVS21-004 editorial prose/captions and TVS-002 p16 T8 RouteDirectionEnumeration instead of RouteDeviationEnumeration remain within existing identities. TVS-001 V2.4 and TVS-003 V2.2+ remain separate, not applied to V2.1. In particular SOURCE_LOCATOR_REVIEW_DRTVS21_003_2026-11-25.md and canonical DRTVS21-003 already expressly withdraw the old positive local XSD statement by EV150, preserving original deep-read report. This discrepancy was already corrected; do not create another finding or correction credit. Exact six-member local group and six globals independently reread. No fresh compile, instance tests, scope or runtime mapping changes.

p18 table directory not locator authority. p19 actual references: (1) VDV301-2-0 Base Services V2.0 02/2018; (2) VDV301-2-1 Common data structures and enumerations 05/2017 explicitly dated; (3) VDV301-1 V1.0 01/2014; (4) EN13149 physical-layer reference. p20 imprint, p21 back cover. Do not equate reference (1) label with every general convention edition without checking.

## Cited Common 05/2017 original comparison

Actual reused archives16342363242 and16362474663 independently downloaded and rehashed:3176245 bytes SHA256 ec56f7d4c3290cb2848d7f016d2f44b25fc6fcf4286f312e222de85bc37d5f0c;1926291 bytes SHA256 0c0868950ed08c882ae3e300cfcab422e350607c862a25d3df61284250afae58. Both CRC clean, manifest exact COMMON_V1.0 pin a4d53163e5e3b2690887ac5e060d982c1135e1e5c2d6e753c9a151441167a0cf /892769 bytes /36 pages. All36 PNGs technical hash/size/dimensions/full decode passed; actual new visual p1,15,19–22,25–30 (12 pages), not all36 reread. p1 explicitly 05/2017, p30 §3.1 bilingual revision1.1 history confirms document/source ID vs exact selected XSD V1.0 distinction.

| TVS locus, literal cited chapter of (2) | Actual 05/2017 body |
| --- | --- |
| p14 T2 StopInformation, 2.50 | p19 §1.48 T48 |
| p14 §3.2, p15 §3.5/§3.8 at p16/§3.11 p16 Subscribe, 2.54 | p20 §1.51 T51 request; §1.52 T52 response |
| p14 §3.3, p15 §3.6, p16 §3.9, p17 §3.12 Unsubscribe, 2.60 | p22 §1.57 T57 request; §1.58 T58 response |
| p15 T4 TicketRazziaInformationEnumeration, 3.24 | p29 §2.23 T84 |
| p15 T6 LineInformation, 2.31 | p15 §1.31 T31 |
| p16 T8 RouteDirectionEnumeration (wrong type, TVS-002), 3.20 | p28 §2.18 T79 correct RouteDeviationEnumeration, §2.19 T80 distinct RouteDirectionEnumeration |
| p16 T8 DoorOpenStateEnumeration, 3.9 | p25 §2.7 T68 |
| p16 T8 VehicleModeEnumeration, 3.26 | p29 §2.25 T86 |
| p17 T11 TripInformationStructure, 2.57 | p21 §1.54 T54 |

Actual cited 05/2017 document numbering does not match these literal references. Later Common V2.0/V2.1 chapter numbering hypothesis supported by previous Door/CIS original reports; independent relevant actual body comparison and adjacent TVS V2.2–2.4 bibliography/changed reference history still required, dedup and disposition pending. Explicit 05/2017 reference must not be silently relabelled to later Common or treated as merely undated. Candidate reference-locus issue tracked here, no new ID or assertion of all-version scope.

Fresh selected Common V1.0 blob194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c and Enumerations V1.0 a9bea5bc73003ed91ded8519db06c32c4067831d. p15 T31 LineInformation and p19 T48 StopInformation selected member order/occurrences align; p20 T50 StopSequence StopPoint2:*, not request count. p20 T51/52 and p22 T57/58 request Client-IP-Address1:1, ReplyPort/Reply-Path0:1 (selected ReplyPath existing CE-025); immediate response required choice Active or OperationErrorMessage, no Heartbeat. Generic structures do not establish mandatory callback response body. p21 T54 TripInformation revision1.1 AdditionalTextMessage change and added RouteDirection vs exact selected V1.0 (DRCOM10-001); timetable delay units existing later adjudication to be consulted (no new ID), no conversion. p25 T68 DoorOpenState four values match; p26 T70 seven ErrorCode values match (no OperationNotSupported); p28 T79 onroute/offroute/unknown match; T80 distinct direction enum absent selected; p29 T84 razzia/norazzia match; T86 Air vs selected air (CE-007). No semantics inferred from spelling or optionality. No fresh instance test or changed XSD. Prior wrapper and deep-dependency evidence retained; verify actual relevant historical Base rules and wrapper source before staging.

## Next bounded step

Request COMMON_V2.1 physical1,22–32,35–39 via same pinned renderer; compare actual relevant chapter targets, later-numbered hypotheses and historical adjacent TVS sources. Reuse earlier Common V2.0 and Base V2.0/V2.1 original verified archives when exact bytes and required pages are rechecked. Need review explicit citation mismatch against all historical/supplemental findings and adjacent actual TVS bibliographies/history, especially documented V2.4 reference correction, before disposition. Preserve role, protocol, duty, source-identity and selected XSD separation. Accepted24/39,389 recorded/346 reviewed/163 terminal/226 unresolved,88 groups,17 exclusions,5+2 unpaired Gets,3 UDP N/A,0 probes. Historical192, supplemental12 (10 executable/2 context/0 implemented),77/115/0 runtime unchanged. No XSD, SDK/runtime, registry, manufacturer verdict or live invocation changes. No ai-mem update before gated milestone.
