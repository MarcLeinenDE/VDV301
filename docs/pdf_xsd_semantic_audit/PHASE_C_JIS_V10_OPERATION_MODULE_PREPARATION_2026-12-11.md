# Phase C — JIS V1.0 operation module preparation

2026-12-11; PHASE-C-JIS-V10-TRANSFER-28. Parent 5318c714b40fe7c8bf9b05ab41450b870131a15e, VDV3002 source closure handoff48761721926 SUCCESS. Auxiliary 3002 verified 13/13, historical status not independent endpoint authority. Prepared JIS module, schema and standalone validator; not yet in canonical catalog or subscription model. This staging separates independent module acceptance from cross-module transfer; no accepted progress yet.

## Evidence and authority

Re-read complete existing exact pinned DE standalone and EN aggregate JIS review reports, both general-rule reviews, authority preparation and 3002 disposition. Retain prior actual original visual coverage, no fresh PDF page review credit. DE Table1 pp9–11 and EN Table49 pp71–73 have same27 documented names and request/response roles; no explicit operation optionality column. Each row has DE actual inventory/detail locator, separate EN inventory locator and relevant general-rule evidence. Prior explicit correction for SpecificBlockInformation retained (both PDFs say Data, exact XSD DataContent). EN disclaimer p18 preserved, no contemporary German2014 original claim. No new locator inferred from TOC or history. EN detail table evidence remains in prior original review reports, not a second guessed per-row section.

Fresh selected branch blobs JIS 8c303db5a9c0548d66b90174d9c329d33092ad24, Common 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c, Enum a9bea5bc73003ed91ded8519db06c32c4067831d, earlier selected release tags2.0–2.3 verified; JIS upstream2.0 freshly identical. Historical JIS type-only 1ee4d7aeb15f3269c5335313be9e214bdb519d2e and aggregate 41289eaed2674a169fdf77a10a2eff293c76d5c4 retrieved again at upstream1.0, normalized44 named complex types and31 aggregate root-name/type pairs freshly compared to selected service declarations, equality in checked scope. No whole-schema equivalence or aggregate adapter inference, no additional profile. Actual selected service group and globals both31; exact includes. The source pin registry was checked for four primary/comparison source pins. Separate auxiliary 3002 registry stays out of primary source baseline. Existing5 historical JIS findings, 5 supplemental JIS findings, Common comparison findings retained, no new finding or runtime activation.

## Individual operations and normative disposition

|Operation|HTTP|DE detail|Exact request member(s)|Disposition|
|---|---|---|---|---|
|GetAllData|GET|§1.3 p11–12|none|UNRESOLVED|
|SubscribeAllData|POST|§1.4 p12|Client-IP-Address, ReplyPort, ReplyPath|UNRESOLVED|
|UnsubscribeAllData|POST|§1.5 p12|Client-IP-Address, ReplyPort, ReplyPath|UNRESOLVED|
|GetCurrentBlockRef|GET|§1.6 p12–13|none|UNRESOLVED|
|SubscribeCurrentBlockRef|POST|§1.7 p13|Client-IP-Address, ReplyPort, ReplyPath|UNRESOLVED|
|UnsubscribeCurrentBlockRef|POST|§1.8 p13|Client-IP-Address, ReplyPort, ReplyPath|UNRESOLVED|
|RetrievePartialTripSequence|POST|§1.9 p13–14|StartingTripIndex, NumberOfTrips|UNRESOLVED|
|RetrieveSpecificBlockInformation|POST|§1.10 p14|BlockRef|UNRESOLVED|
|RetrieveSpecificStopInformation|POST|§1.11 p15|StopRef|UNRESOLVED|
|RetrieveSpecificTSPPointInformation|POST|§1.12 p15–16|TSPPointRef|UNRESOLVED|
|RetrieveSpecificTimingPointInformation|POST|§1.13 p16–17|TimingPointRef|UNRESOLVED|
|RetrieveSpecificGNSSPointInformation|POST|§1.14 p17|GNSSPointRef|UNRESOLVED|
|RetrieveSpecificBeaconPointInformation|POST|§1.15 p17–18|BeaconRef|UNRESOLVED|
|ListAllDisplayContents|GET|§1.16 p18|none|UNRESOLVED|
|ListAllLineInformation|GET|§1.17 p19|none|UNRESOLVED|
|ListAllDestinationInformation|GET|§1.18 p19–20|none|UNRESOLVED|
|ListAllViaPoint|GET|§1.19 p20|none|UNRESOLVED|
|ListAllAdditionalDisplayInformation|GET|§1.20 p20–21|none|UNRESOLVED|
|ListAllRoutes|GET|§1.21 p21|none|UNRESOLVED|
|RetrieveAllRoutesPerLine|POST|§1.22 p22|LineRef|UNRESOLVED|
|SetBlockNumber|POST|§1.23 p22|BlockRef|UNRESOLVED|
|SetTripRef|POST|§1.24 p22|TripRef|UNRESOLVED|
|SetDisplayContent|POST|§1.25 p23|DisplayContent|UNRESOLVED|
|SetCurrentTripIndex|POST|§1.26 p23|CurrentTripIndex|UNRESOLVED|
|SetCurrentStopIndex|POST|§1.27 p23|CurrentStopIndex|UNRESOLVED|
|SetAdditionalAnnouncement|POST|§1.28 p24|AdditionalAnnouncement|UNRESOLVED|
|SetAdditionalTextMessage|POST|§1.29 p24|AdditionalTextMessage|UNRESOLVED|

Both original service descriptions positively assign timetable-derived information to JIS and describe block/trip setting; neither establishes a universal minimum of individual operation support or explicit permission to omit each operation. Each row records actual inventory and detailed source, relevant general rule, separate reason and unresolved duty. General startup/configuration establishes configured functional provision, not support of every operation. Same-data clauses DE35–36 §4.1.3 and EN36 §6.1.3 support only two documented conditional families AllData/CurrentBlockRef; independent applicability and support evidence required. No independent Get baseline established. Retrieve/List/Set are not triplets. 2 Get +6 List GET without request; 8 Retrieve +4 lifecycle +7 Set POST. Distinct RetrieveAllRoutesPerLineResponse root shares exact ListAllRoutesResponseStructure, not an alias. Four generic lifecycle request/response contexts are Common types only, seven Set response contexts generic DataAcceptedResponseStructure, not declared service response roots. Choice errors carry IBIS-IP.string with required Value and optional enum; no OperationNotSupported enum, no universal unsupported encoding. No inferred callback root/HTTP or XML ACK/heartbeat/interval; immediate Set response not callback ACK, not guaranteed success. Set request members are mutation data, not selection parameters. Explicit new module operation kind list/state_change and effect journey_state_mutation preserve read vs write distinction without adding execution capability. Set and lifecycle require explicit opt-in, all automatic probes false.

Module sdk_manifest/service_operation_obligations_jis_v10_v0.1.json; strict reviewed-row schema sdk_manifest/service_operation_obligations_jis_v10_v0.1.schema.json; standalone validator tools/validate_service_operation_obligations_jis_v10_v0_1.py checks exact blob/closure/group/globals, request/response members, source pins, role/transport, safety, historical findings structural guards and46 negative controls. Full existing schema gate invokes module as separate step and path trigger; no canonical pointer/count edits yet. Tests prepared, not executed at commit time. After successful full schema and handoff, integrate module, catalog and two family records with exact pointer/count changes and canonical validators; anticipated19/39,377 operations,334 reviewed,163 terminal,214 unresolved,85 groups,17 exclusions,5+2 unpaired Gets,0 probes, not credited now. Existing18/39,350/307/163/187,83 groups,192 historical,7 supplement(6 executable/1 context)/0 implemented,77/115/0 runtime unchanged. No XSD/live/ai-mem changes.
