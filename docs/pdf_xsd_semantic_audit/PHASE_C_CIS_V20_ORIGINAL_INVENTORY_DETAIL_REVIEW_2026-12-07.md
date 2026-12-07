# Phase C — CIS V2.0 original inventory and service detail review

2026-12-07. PHASE-C-CIS-V20-TRANSFER-24. Parent b5f8607bfeebf48a4c31ffb34573abc17e6e8ec3. Handoff47819243731 and pinned renderer47819243847 SUCCESS.

## Verified source and visual scope

Artifact16059391994, local 2865620 bytes, SHA256 54789f31d7a67b7b650ae4a9bb92732a498edb01f9bcd69696efb4e7ea92ad0d matches GitHub metadata; ZIP CRC clean. Manifest source CIS_V2.0, official https://www.vdv.de/301-2-3sds-v-2-0.pdfx, SHA256 d4a4a0ab89b1dfbf47a2d69e5bd73ec511bb515fff0c147794087ed0ebbecf3d, 810529 bytes, pin evidence33736316368, 25 physical pages, 160dpi. All 19 requested PNG entries pp7–25 verified individually against manifest SHA256/size/full PIL decode/dimensions1323x1871. Actual visually read pp8–24 inclusive (17 distinct physical/printed page pairs), including full inventory and service-specific details; p7 and p25 technical/navigation only. Printed page numbers and footer 02/2018 agree in inspected pages. No local raw PDF rehash. Cumulative CIS V2.0 one archive, 19 technical PNG entries, 17 actual visual source-page pairs.

## Service role and distinct functional evidence

Actual p8 §1.1 German and English, continued p9: central provision of passenger-information content for devices in/on vehicle, planned/realtime data and vehicle status; consistency is the design purpose. Layout/presentation not supplied by CIS, retained by device or HTMLDisplayService/MatrixDisplayService. HTTP service. p9 §1.2 explicitly names GetAllData/SubscribeAllData for all data available at request time, explains that this single data family may suffice in many cases, and describes partial-data operations to reduce parsing burden for low-performing clients. Functional table describes eight Get purposes plus RetrievePartialStopSequence; Subscribe/Unsubscribe not duplicated in this functional summary because they relate to same data structures. Positive explicit AllData functional evidence differs from mere inventory; do not treat as proof either of unconditional independent Get duty or of optional omission of all partial families, nor assume both AllData operations mandatory without independent convention/role review. Retain possible minimum/alternative interpretation for active disproof. No automatic transfer from V1.0. No client invocation duty inferred. Review Base editions independently and exact cross-reference boundary before final classification.

## Actual 25-row inventory and body locators

Table1 pp10–12, §1.2, confirms 25 unmarked operations, eight exact Get/Subscribe/Unsubscribe triplets plus RetrievePartialStopSequence. No explicit optional markings in inventory; no mandatory inference from this alone. p12 §1.3 delegates reading conventions to VDV301-2 Base Services section6. No edition stated in this reference.

|Family suffix|Inventory Table1 page(s)|Get detail (section; pages; tables)|Subscribe detail|Unsubscribe detail|
|---|---|---|---|---|
|AllData|10|1.4;12–13;2–3|1.5 p13|1.6 p13|
|CurrentAnnouncement|10|1.7;13–14;4–5|1.8 p14|1.9 p14|
|CurrentConnectionInformation|10|1.10;14–15;6–7|1.11 p15|1.12 p15|
|CurrentDisplayContent|10 (Unsubscribe spans10–11)|1.13;15–16;8–9|1.14 p16|1.15 p16|
|CurrentStopPoint|11|1.16;16;10–11|1.17 p17|1.18 p17|
|CurrentStopIndex|11|1.19;17;12–13|1.20 p17|1.21 p17|
|TripData|11|1.22;18;14–15|1.23 p18|1.24 p18|
|VehicleData|11|1.25;18–19;16–17|1.26 p19|1.27 p19|

Eight Get inventory requests dash and each detail explicitly no request structure; responses CustomerInformationService.Get{family}ResponseStructure. Each of eight Subscribe and eight Unsubscribe detailed bodies explicitly delegates respective request/response structures to VDV301-2-1, no edition literal. RetrievePartialStopSequence inventory p12, §1.28 pp20 Tables18–20, exact full request/response structure names in inventory; required StartingStopIndex and NumberOfStopPoints IBIS-IP.int, response Choice PartialStopSequenceData or OperationErrorMessage IBIS-IP.string, data mandatory TimeStamp and StopSequence. No invented request range, callback, or group. p21 starts version history, p22 references and p23 table list; no further service detail beyond p20.

## Fresh selected XSD comparison

Actual exact service fa8f0a51ad5f612660c9532c8557ad1ca473a908, Common 8608e3dcd665c197c34da7f6ec6af5a3758da164, Enum 27e3c183b00381d959622d13c10543123af8eef6 reread. 19 named service complex types, ten globals and matching operation group local members as established in parent; no duplicated generic service roots. All nine response Choices data or OperationErrorMessage, exact selected data child names. Actual p13 Table3 AllData: TimeStamp/VehicleRef/DefaultLanguage/CurrentStopIndex1:1, TripInformation1:2, VehicleInformationGroup RouteDeviation1:1, DoorState/InPanic/VehicleStopRequested/ExitSide/MovingDirectionForward/VehicleMode/SpeakerActive/StopInformationActive0:1, matches selected order/types/cardinality. p19 Table17 VehicleData TimeStamp/VehicleRef and same group, matches. p14 Table5 CurrentAnnouncement required TimeStamp and CurrentAnnouncement. p15 Table7 CurrentConnection required TimeStamp, CurrentConnection0:*; p16 Table9 CurrentDisplayContent required TimeStamp and CurrentDisplayContent1:*; p16 Table11 CurrentStopPoint mandatory TimeStamp and StopInformation; p17 Table13 CurrentStopIndex TimeStamp and IBIS-IP.int1:1; p18 Table15 TripData TimeStamp/VehicleRef/DefaultLanguage/TripInformation/CurrentStopIndex1:1, matches. p20 Tables18–20 Retrieve fields as above match. Selected Common StopSequenceStructure StopPoint2:*, not a guarantee of returned count or valid request range. Selected generic Common Subscribe/Unsubscribe Client-IP-Address1:1, ReplyPort/ReplyPath0:1; response choice Active or OperationErrorMessage, no Heartbeat. Exact ErrorCodeEnumeration seven values DataEstimated, FaultData, NoScheduleDataAvailable, DeviceMissing, NoServiceResponse, ImportantDataNotAvailable, DataNotValid; no OperationNotSupported. Independent selected Common original review and Base convention review still pending. No new instance test.

## Existing findings preserved

- CIS-002 confirmed non-defect shared modelling: all 16 actual explicit generic Common references, no service-specific duplicate types/root adaptation. No inferred callback ACK.
- CIS-003 confirmed wrong response-root documentary reference: p15 Table6 GetCurrentConnectionResponse versus p10 full inventory and actual full XSD root GetCurrentConnectionInformationResponse. Table6/7 also show shortened data type label CurrentConnectionData; selected type CurrentConnectionInformationData, actual response child CurrentConnectionData distinct. Retain as separate candidate observation without widening frozen finding scope or creating alias.
- CIS-004 confirmed wrong request-root documentary reference: p20 Table18 RetrievePartialStopRequest versus p12 full inventory and selected full RetrievePartialStopSequenceRequest. Existing EV-125 run33744039627 root boundary preserved, not reexecuted.
- CIS-001 V1.1 authority gap remains separate. CIS-005 scope V2.2/V2.3 not inherited. No new IDs, no reclassification. 
- p21 §2.1.1 explicitly no functional upgrade; §2.1.2 records CurrentDisplayContent maxOccurs unbounded and CurrentConnection minOccurs0/maxOccurs unbounded; confirms selected changes and distinguishes them from V1.1-era additions of group fields (do not date those additions to V2.0 solely from comparison to V1.0). §2.1.3 added reading guideline and corrected inventory typos, does not repair actual Table6/18 defects. 
- p22 references VDV301-2 English label literally Interface Specification V1.0, while §1.3 p12 references Base Services section6 and VDV301-2-1 Common reference has no edition. Do not ignore or silently resolve this reference tension; check the front matter and actual applicable Base2.0 and2.1 bodies, keep historical V1.0 reference separate. The exact selected V2.0 Common/Enum closure is official under both release tags, not altered by bibliography. p23 table list corroborates locators but not used instead of body.

## Next bounded request

Request CIS_V2.0 pp1–6 to inspect publication cover/foreword/edition scope, independently verify new archive. Then reacquire existing pinned Common V2.0 archives16016203311/16017687170 and request missing relevant body pages if necessary; independently check selected Common dependencies, wrapper, enum and generic response structure. Review historical bibliography tension and Base2.0/2.1 actual table conventions, transport, configuration/role and family applicability with explicit AllData evidence; determine scope before individual duties. Do not default 25 UNRESOLVED or promote AllData from purpose alone; no final duty or catalog changes yet. Accepted14/39,266/232/163/103,59 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime/live changes. Full gates and checked ai-mem milestone after transfer.
