# Phase C — CIS V2.0 selected Common completion and independent family convention review

2026-12-07. PHASE-C-CIS-V20-TRANSFER-24. Parent 816597c38a5373a70c7636d0fef8872ccb63840e. Handoff47824172056 and renderer47824172100 SUCCESS.

## Independent archive verification and actual visual scope

- Common archive16061307452: local 3333904 bytes, SHA256 89070ede92ebd9fc691b2ea60811ca89302126e0a2d4e1d52c0b9572c9bfe377 matches GitHub metadata, CRC clean. Exact manifest COMMON_V2.0 official URL https://www.vdv.de/301-2-1-sds-v-2-0.pdfx, SHA256 23806f025d0412c1b5f9c2ac98ee3cd0c1c08cc97aba4f0dd2eb88c485182088, 946088 bytes, pin33279811315, 45 physical pages, 160dpi. All 24 requested PNGs pp3–15,19–21,27,29,31,33,38–41 individually checked for size/hash/full decode/dimensions. Actual new visual pp3,4,9–15,19,27,29,31,33,38,39 (16); pp5–8,20–21,40–41 technical/navigation only.
- Reused already counted exact verified Common archives16016203311/16017687170; actual additional visual pp17,22,26 (three). No double technical credit.
- Reused Base archive16000190115, local3944770 bytes, SHA256 56ea004bb5ee82b7baab4f6ce17747ec1de818ed9d392749a526a9a28619b9ab matches prior independently verified digest; exact source VDV301-2_BASE_V2.0 pin fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 /2374295 bytes, 19 PNGs pp52–56,66–72,76–80,101–102 individually verified, CRC clean. Actual new visual pp52–53.
- Reused Base archive16000203032, local4093947 bytes, SHA256 de597e1c4721b87fd04b6d0579301ce63640079ca19e02c7f9da6598e58cc675 matches prior independently verified digest; exact source VDV301-2_BASE_V2.1 pin 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a /2671005 bytes, 20 PNGs pp53–58,68–74,77–81,114–115 individually verified, CRC clean. Actual new visual pp53–54.
- Cumulative CIS V2.0 seven distinct archives,103 technical PNG entries (40+24+19+20),50 distinct actual visual source-page pairs (27+16+3+4). No raw PDF rehashed locally, no visual credit for technical-only pages.

## Selected Common body and exact scope

Actual Common p3 confirms VDV301-2-1 V2.0 02/2018 and p4 independent common publication, bilingual foreword, references VDV301-2 for technical foundations, no edition literal. Fresh selected Common8608e3dcd665c197c34da7f6ec6af5a3758da164 and Enum27e3c183b00381d959622d13c10543123af8eef6 declaration bodies inspected, exact release closure unchanged.

|Actual locator|Selected schema comparison|
|---|---|
|pp9–12 §§1.2,1.5–1.11,1.13 Tables2,5–11,13|Nine relevant primitive wrappers boolean,dateTime,double,duration,int,language,NMTOKEN,nonNegativeInteger,string have Value1:1 of exact xs primitive and ErrorCode0:1.|
|p13 §1.17 Table17 InternationalTextType|PDF Value IBIS-IP.string and Language IBIS-IP.language; selected direct xs:string and xs:language, both required, ErrorCode0:1. DRCOM20-001 confirmed in exact V2.0 scope; no nested wrappers.|
|p14 §2.1 Table1 AdditionalAnnouncement|AnnouncementRef1:1, text/TTS0:*; PDF mandatory choice ImmediateInformation, PeriodicalInformation, InformationAtSpecificPoint vs selected optional choice ImmediateInformation, PeriodicalInformation, SpecificPoint. CE-013 retained.|
|p14 §2.2 Table2 Announcement|AnnouncementRef1:1 and text/TTS0:* match.|
|p17 §2.13 Table13 Destination|DestinationRef1:1, DestinationName/DestinationShortName0:* match.|
|p19 §2.19 Table19 DisplayContent|DisplayContentRef0:1, LineInformation and Destination1:1, ViaPoint and AdditionalInformation0:*, optional display policy members Priority/nonNegativeInteger, PeriodDuration/duration and Duration/duration each0:1 match selected.|
|p22 §2.31 Table31 LineInformation|LineRef1:1, LineName and LineShortName0:*, LineNumber0:1 match.|
|p26 §2.49 Table49 SpecificPoint|PointRef NMTOKEN and DistanceToPreviousPoint double wrappers1:1 match.|
|p27 §2.50 Table50 StopInformation|StopIndex/StopRef1:1, StopName/DisplayContent1:*, StopAlternativeName/StopAnnouncement/Connection/FareZone0:*, Platform/ArrivalScheduled/DepartureScheduled/RecordedArrivalTime/DistanceToNextStop0:1 match.|
|p29 §2.57 Table57 TripInformation|TripRef/StopSequence1:1; LocationState/TimetableDelay/RouteDirection0:1 and AdditionalAnnouncement0:* match. AdditionalTextMessage InternationalTextType PDF0:* vs selected0:1. CE-005 V2.0 scope confirmed, no widening to V1.0.|
|p33 §3.9 Table73 DoorOpenStateEnumeration|DoorsOpen,AllDoorsClosed,SingleDoorOpen,SingleDoorClosed match. Direct enum in CIS, not a Common DoorState wrapper.|

Actual pp38–39 §4.1.1–2 version history assigns RouteDirection addition, ScheduledDepartureTime addition and AdditionalTextMessage type change to V1.1. §4.2.2 records DisplayContent in Connection minOccurs0 and AdditionalTextMessage maxOccurs unbounded; first matches selected, second remains a PDF/XSD mismatch CE-005. §4.2.3 expressly records correction of ExpectedDepatureTime typo in V1.0/1.1 to ExpectedDepartureTime in V2.0, confirmed selected. These historical changes do not authorize any cross-version substitution or field aliases.

Relevant CIS dependency body review complete together with preceding Common checkpoint (Connection, DataAcceptedResponse, StopSequence, generic Subscribe/Unsubscribe, Vehicle/ViaPoint, remaining relevant enums). Not a new exhaustive audit of every unrelated Common declaration. Canonical semantic registry re-read: CE-005 V2.0–V2.3 and candidate2.4 only; CE-013 exact historical scope; DRCOM20-001 explicitly selected V2.0 Value/Language types. CE-025, CE-007, DRCOM10-002 retained from prior body review. No new XML instance tests or changes to register.

## Base convention comparison (first bounded subset)

Actual Base V2.0 p52 §4.1.3 and Base V2.1 p53 §4.1.3, both bilingual same direct clauses: Get implies Subscribe and/or Unsubscribe for same data, Subscribe implies Unsubscribe and Get, Unsubscribe implies Subscribe and Get. This is documented operation-existence convention. Conditional provider-support application remains independent, no automatic inference of provider support, no unconditional individual Get baseline. Actual V2.0 pp52–53 and V2.1 pp53–54 §4.1.4 Get current valid data without parameters versus Retrieve supplied dataset determines response. Retrieve separate, no subscription family. §4.1.5 DMS-specific device activation/deactivation and §4.2 UDP not CIS HTTP duty. No assumption of specific applicable Base edition merely because these clauses agree. CIS p9 explicit AllData functional provision remains stronger positive evidence than inventory; need compare complete applicable architecture, service roles, HTTP behavior and documentation conventions before final independent obligation classification. No individual row marked MANDATORY/OPTIONAL/CONDITIONAL or final UNRESOLVED in this checkpoint.

## Next bounded step

Reacquire or reuse exact pinned Base V2.0 archives16025190365 (pp41–48,57–59) and16022563629 (pp49–51,60–65,73–75), and Base V2.1 archive16025609832 (pp41–52,59–67,75–76), verified archive16000190115/16000203032 already extracted for remaining pages. Independently verify all reused archive/PNG bytes and visibly read relevant HTTP/operation conventions, discovery, architecture, startup and table-reading section6 in both editions (actual body, not TOC). Active disproof of AllData baseline: consider explicit CIS p9 full-data access description, configured service role, generic existence rules and partial-data descriptions separately. Compare historical bibliography Base V1.0 reference only in its own scope; no silent resolution or later edition substitution. No automatic probe, manufacturer verdict, callback ACK inference or XSD changes. Accepted14/39,266/232/163/103,59 groups,192 IDs,0 automatic probes unchanged. Full gates and checked ai-mem milestone after transfer.
