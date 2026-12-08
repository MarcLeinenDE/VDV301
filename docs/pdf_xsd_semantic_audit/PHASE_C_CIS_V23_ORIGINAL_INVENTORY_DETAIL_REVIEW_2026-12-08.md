# Phase C — CIS V2.3 original inventory and detail review

2026-12-08. PHASE-C-CIS-V23-TRANSFER-26. Parent 46f236c6b54df0e304daa8f77d1cdeef6df19ef9. Pinned source CIS_V2.3 (VDV 301-2-3, 12/2020), https://www.vdv.de/301-2-3-sdes-v2-3-customerinformationservice.pdfx, SHA256 b9e057a96dfbd824e18b4ace0958a6f80f62cd853ad6360bc2c76ea5db837f87,480140 bytes,27 physical pages, corrected pin33736316368. Renderer47952260513 job147093102604 and handoff47952260495 SUCCESS. Downloaded exact artifact16120285310, locally calculated SHA256 b6852549909ee54631ede8a7c91b5bd288ff3973f7a79e2c421e7cea7bb4f4c2,4141688 bytes matches GitHub metadata, CRC clean. Manifest identity/source hash/size/page count/pin/URL checked; all27 PNGs exact sizes, hashes, pixel dimensions (1323x1871), full decode independently checked. Actual visual inspection all27 physical pages via paired full-page images; original text navigation only auxiliary. Raw PDF verification performed by pinned renderer, not locally repeated.

## Identity and context
pp1,3 show V2.3 12/2020; p2 blank; p4 DE/EN foreword separate publications, English PassengerInformationService label not executable alias. NEW p4 bold reference to VDV Mitteilung 3003 and CIS Tool for further element description/use; p23 §2.3.2 explicitly records reference to CIS Tool in foreword, §2.3.1 empty (not affirmative no-change proof). Treat references as material leads for independent duty/usage review, not authority to replace exact XSD or infer obligations from tool behavior. No 3003/CIS Tool inspection yet. pp5–6 TOC omits §2.3 despite actual body p23; p25 Table1 index points p12 only but actual inventory starts p10. Body locators govern. p7 abbreviations; pp26–27 imprint/back cover.
pp8 §1.1 and9 §1 functional objective complete consistent passenger content for onboard displays and announcements; content not layout, HTMLDisplayService/MatrixDisplayService add layout, HTTP service. p9 §1.2 positive full-data provision named GetAllData/SubscribeAllData, frequently one operation suffices, partial operations facilitate low-performing devices. Does not itself explicitly set named individual/disjunctive support baseline or permit omission of partial families; hold standalone dispositions pending GC and newly referenced 3003/CIS Tool contextual review, not inherited V2.2 conclusion. Functional-purpose table pp9–10 gives eight Get and Retrieve purposes; Subscribe/Unsubscribe not individually described there by stated convention. Full operation inventory actual Table1 pp10–12 has 25 names, request/response types, no explicit support-status column. Eight Get request dash, 16 lifecycle rows use generic Common request/response, Retrieve separate typed request and response. No callback ACK evidence in this table. p12 §1.3 refers VDV301-2 Base Services section6; p24 bibliography item4 names Interface Specification V1.0; exact exclusive intended Base edition unresolved. p12 §1.4 Figure1 and p13 matrix distinguish LocationState/current stop index and dependent Current values, operational data semantics not endpoint requirement.

## Exact body inventory and detail locators
|Operation|Table1 printed pages|Detail section|Detail pages|Tables|
|---|---|---|---|---|
|GetAllData|10|1.5|13,14|2–3|
|SubscribeAllData|10|1.6|14|— generic reference to VDV301-2-1|
|UnsubscribeAllData|10|1.7|14|— generic reference to VDV301-2-1|
|GetCurrentAnnouncement|10|1.8|15|4–5|
|SubscribeCurrentAnnouncement|10|1.9|15|— generic reference to VDV301-2-1|
|UnsubscribeCurrentAnnouncement|10|1.10|15|— generic reference to VDV301-2-1|
|GetCurrentConnectionInformation|10,11|1.11|15,16|6–7|
|SubscribeCurrentConnectionInformation|11|1.12|16|— generic reference to VDV301-2-1|
|UnsubscribeCurrentConnectionInformation|11|1.13|16|— generic reference to VDV301-2-1|
|GetCurrentDisplayContent|11|1.14|16,17|8–9|
|SubscribeCurrentDisplayContent|11|1.15|17|— generic reference to VDV301-2-1|
|UnsubscribeCurrentDisplayContent|11|1.16|17|— generic reference to VDV301-2-1|
|GetCurrentStopPoint|11|1.17|17|10–11|
|SubscribeCurrentStopPoint|11|1.18|17|— generic reference to VDV301-2-1|
|UnsubscribeCurrentStopPoint|11|1.19|18|— generic reference to VDV301-2-1|
|GetCurrentStopIndex|11|1.20|18|12–13|
|SubscribeCurrentStopIndex|11|1.21|18|— generic reference to VDV301-2-1|
|UnsubscribeCurrentStopIndex|11|1.22|18|— generic reference to VDV301-2-1|
|GetTripData|11|1.23|18,19|14–15|
|SubscribeTripData|12|1.24|19|— generic reference to VDV301-2-1|
|UnsubscribeTripData|12|1.25|19|— generic reference to VDV301-2-1|
|GetVehicleData|12|1.26|20|16–17|
|SubscribeVehicleData|12|1.27|20|— generic reference to VDV301-2-1|
|UnsubscribeVehicleData|12|1.28|21|— generic reference to VDV301-2-1|
|RetrievePartialStopSequence|12|1.29|21|18–20|

## Actual body and static XSD comparison
All eight Get detail request paragraphs §§1.5.1/1.8.1/1.11.1/1.14.1/1.17.1/1.20.1/1.23.1/1.26.1 explicitly no request structure. Nine response tables (eight Get, Retrieve) show one-of data/error choice marked -1:1, actual XSD choice; notation provenance pending GC review. All 16 lifecycle detail paragraphs refer generic VDV301-2-1 SubscribeRequest/SubscribeResponse or UnsubscribeRequest/UnsubscribeResponse. CIS-002 intentional shared structures, no new finding.
- p13 §1.5.2 T2 GetAllDataResponse choice AllData/OperationErrorMessage. p14 T3 TimeStamp,VehicleRef,DefaultLanguage 1:1, GlobalDisplayContent0:* before TripInformation0:2, CurrentStopIndex1:1, VehicleInformationGroup. GlobalDisplayContent and TripInformation bold despite optional numeric cardinality; XSD order after vehicle group, not before TripInformation. Candidate notation/order observation only; actual GC definitions pending. RouteDeviation1:1; other group entries0:1, VehicleMode discouraged from V2.2, not prohibited by XSD; MyOwnVehicleMode NetexMode; TripState selects display content. p14 §§1.6–1.7 generic lifecycle.
- p15 §1.8 T4/5 CurrentAnnouncementData TimeStamp and CurrentAnnouncement1:1; §§1.9–1.10 generic. §1.11 request p15, response p16 §1.11.2 T6 shortened GetCurrentConnectionResponse, T7 shortened CurrentConnectionData type (actual qualified full CurrentConnectionInformationData; child CurrentConnectionData correct); CurrentConnection0:*. CIS-003 retained; no new root alias; candidate detail type naming observation separate. p16 §§1.12–1.13 generic. p16–17 §1.14 T8/9 CurrentDisplayContent1:* matches selected XSD; p17 §§1.15–1.16 generic. §1.17 T10/11 CurrentStopPoint1:1; §1.18 generic. p18 §1.19 generic, §1.20 T12/13 CurrentStopIndex1:1 IBIS-IP.int; §§1.21–1.22 generic; §1.23 request p18.
- p19 §1.23.2 T14/15 TripData TimeStamp/VehicleRef/DefaultLanguage/TripInformation/CurrentStopIndex each1:1, no added service-local fields. §§1.24–1.25 generic. p20 §1.26 T16/17 VehicleData TimeStamp/VehicleRef1:1, RouteDeviation1:1, remaining fields0:1. MyOwnVehicleMode PtModesEnumeration contradicts T3 actual NetexMode, CIS-005 persists; TripState outside depicted group but actual optional last group member (candidate observation, GC notation pending). §1.27 generic, p21 §1.28 generic.
- p21 §1.29.1 T18 shortened RetrievePartialStopRequest versus actual full qualified root RetrievePartialStopSequenceRequest (CIS-004). StartingStopIndex and NumberOfStopPoints IBIS-IP.int1:1; no explicit range or exact returned-count promise. §1.29.2 T19/20 data/error choice; TimeStamp and StopSequence1:1. Actual Common StopSequence min2 not request range. No synthesized Get/Subscribe family.
- p22 history V2.0 CurrentDisplayContent max unbounded, CurrentConnection0:*, section1.3 and inventory corrections; V2.2 GlobalDisplayContent/TripState/Myownvehicle, CurrentStopIndex clarification, TripInformation0:2, use MyOwnVehicle instead of VehicleMode. History explanatory only. p23 V2.3 records CIS Tool reference, not additional direct service structures; exact Common2.3 adds24 local elements in three types (prior preparation), verify original Common before transfer. p24 references CEN/TS13149-7:2015 and -8:2013, VDV301-1/2/2-1; no external protocol substitution. p25 list tables not authority.
- Existing EV-125 executable evidence retained, not newly executed. No new finding ID, no changes to source/semantic/boundary/runtime registries, no XSD changes, no live actions.

## Next
Render exact Common V2.3 relevant body pages including new display/stop/trip fields, generic structures/ACK/errors, primitive text and NetexMode, CE-023 continuation and DRCOM23-001. Request initial body pages 1–40 (physical, not assumed section locators); determine remaining relevant pages from actual manifest/page navigation. GC V2.3 independently inspect bilingual architecture, transport, event semantics, notation and group obligations. Newly explicit 3003/CIS Tool reference requires targeted provenance/source assessment; do not treat unrelated user note as standard. All standalone support dispositions pending, no catalog rows or probes added. Accepted16/39,316 recorded,282 reviewed,163 terminal,153 unresolved,75 groups,192 historical IDs,0 automatic probes.
