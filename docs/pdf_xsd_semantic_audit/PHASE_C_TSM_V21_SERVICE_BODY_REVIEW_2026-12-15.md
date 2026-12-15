# Phase C — TSM V2.1 original service-body checkpoint

2026-12-15, PHASE-C-TSM-V21-TRANSFER-42. Parent `ea5da6c5f3290482f2fbf476321dad9aa30f6bbd`. Exact authority-preparation handoff49527009996/job152481091525 SUCCESS, actual depth-2 checkout and PASS log verified.

## Original render evidence

TRAINSET_V2.1 05/2018, registered URL https://www.vdv.de/vdv-301-2-14-v2-1-sds-trainsetservices.pdfx, SHA256 8eb53f2e960d125382e22d9c58dff8685c041001cf39a87ed4d12bb266bbe12e, 1708401 bytes, 51 pages, source pin33226637254. Both existing render archives downloaded; actual GitHub run/artifact associations, ZIP size/SHA256/CRC, manifest source ID/hash/size/page count/pin and every PNG size/hash/dimensions/PIL verify+full decode checked. Exactly 51 distinct pages, no duplicate or missing page. Raw publisher PDF not downloaded or rehashed in this checkpoint; no OCR or fresh external catalogue search. Actual visible pages exactly 13, other 38 integrity-only.

| Artifact / run | PNGs | Bytes | SHA256 |
|---|---:|---:|---|
|16705291962 /49184374464|36|6755976|34cfb1082989dd7d98a7fef0f990a05f29bf1fa9e2b32542fc25ce63c8abce4e|
|16718622907 /49215472736|15|2144619|61beb97cb75718cc7a103118c8386cc163ee9c8be017ad1e5a773227347c19b7|

| Visible printed page | PNG SHA256 |
|---|---|
|19|6eb8466197c964f0315224e16cdf244d023698d65557a6399987ead8691305d6|
|21|6a3e80f4249399c994adc70c316a6563f3d72d1920a4840b30452006b353c67c|
|26|5bf2ba16bc731977f0f84038eec22fd5a2f35f9ce70aa8be3125f0ab6e8cdcb6|
|27|c1ffbb173281a1e3097d338cd02a6ed8c91d8e564cf89b6338b1ec0dfdf05d90|
|28|cac78fff83a4e8335782809899ce854138adfa9b4a1d8034d18cd2fc8ad1c674|
|29|3a76afb21b6b8498730409c0260aa4486f6e31ba8929577f624baba87b551dcc|
|30|9a73583c75bf34ed3a3b66eb249128c6cfa716ed15dd919a0ee81104facfc74e|
|31|1b3970fcbc07a742667bb952442c3f100175d3acadf4bf80d3f88dc405465177|
|39|74c8efb518630fb070982fa99627d88bbabee5729cb19ffca8a5470fcd896687|
|42|c02cc4a26a337081fb8f50c13fe2f5166c96501a9294bef89207bc0d3919f45d|
|43|0eb70688317586cc0cb14dc23a9e79968e3d0880e8024043c9355885007e16a0|
|44|0829d150beb4992122fbe2fb63375c73205acb3c2f6425d0a6b7b6f68b5b69d4|
|49|28652b6b373dc92ffe0f17f1550fdc598614575d3dd21b41d11f4d7b1560f494|

## Complete §5 service body and initial independent duty assessment

Actual pp19/21 §§3.1–3.2 DE/EN permit partial implementation in most cases, but also require a solution for assignment of OBU roles and reinitialization of trainset communication when composition changes. Do not equate general flexibility with permission to omit an explicitly required role-scoped operation. Conversely role/function description alone is not universal device support evidence. Actual p27 §5.2 explicitly requires TSM provision by each OBU participating in trainset IP network, service only in that network. p30 §5.5.3 explicitly says all OBUs in trainset network provide GetTrainSetComposition, and imposes latest-composition information on slave OBUs providing it. This is stronger direct scoped evidence than TSI and must be considered for an independent Get baseline; final classification requires remaining context and general-rule review. No blanket duty for non-OBU or coach-only devices.

p26 §5.1 describes active/passive cabins and Master/Slave/Neutral activation state; TSM is a recommended communication method for changes, including rationale for why TSI from train computer is not always available and timing of triggers may depend on operational aspects. Keep service-provision requirement, role-conditioned invocation, communication recommendation and authorization separate. Do not infer universal command authorization, transition timing, or infer support solely from a schema root.

Actual p28 §5.5 unnumbered operation overview exactly five entries:
- SetSlaveMode: request SetSlaveModeRequestStructure, response DataAcceptedResponseStructure. p28 §5.5.1 master OBU calls slave OBU and master coach number supplied; role and IP-to-coach association purpose. p29 §5.5.1.1 embedded exact request QName/type/mandatory CoachNumberOfMaster IBIS-IP.string, §5.5.1.2 immediate acknowledgement with service-specific SetSlaveModeResponse / DataAcceptedResponseStructure exclusive choice. No permission to execute commands.
- SetNeutralMode: request type cell empty; response DataAcceptedResponseStructure. p29 §5.5.2 role-change notice to slave OBUs, master itself changes to neutral after all slave OBUs set neutral; §5.5.2.1 explicitly no transmitted data; §5.5.2.2/p30 exact service-specific response and choice. Selected XSD nevertheless declares an empty SetNeutralModeRequest sequence. Distinguish empty structural root from documented no-body request; independently verify Base2.0 transport and any exceptions before deciding HTTP method; no synthetic payload or inference of safety from GET. §9 example language about external neutral trigger vs §5.5.2 completion order requires careful distinction between trigger and final state, not immediate new contradiction or permission.
- GetTrainSetComposition: p28 request cell empty, response cell names TSI response; p30 §5.5.3.1 no data, §5.5.3.2 actual TSM historical response declaration TrainSetManagementService.GetTrainSetComposition, same-name local member from exact XSD and shared TSI type. TSM-001 confirmed; do not make a corrected alias or import TSI root from overview. Flat diagram consistent with historical compositor, but CoupledSide solid vs CoachType dashed reconfirms DRTRAINSET-002 optionality finding. Shared historical single-record limitation TSI-001 distinct; TSM-002/003 V2.2 only. No added finding count.
- SubscribeTrainSetComposition and UnsubscribeTrainSetComposition: both inventory request/response type cells blank, p31 §§5.5.4/5 delegate generic lifecycle structures to Common. Exact selected Common2.0 type-only declarations have no global roots, prior authority report; do not invent lifecycle QName, heartbeat or required callback receipt. Need Base and Common body checks, explicit independent baseline/applicability and established-subscription termination conditions before classification.

p27 §5.3 complete bare SRV example contradicts p39 §7 explicit required ServiceName_CoachX_ form for trainset IP network; already DRTRAINSET-001, not another ID. Base service name alone is not wrong, device suffix recommendation not a universally mandatory field. p27 §5.4 HTTP and TXT multicast/sntp-server not required. Do not infer fixed port or capability from the example.

## Initial role-change and subscription context

Actual p42 §9 requires service communication reinitialization in trainset IP network after role change, recommends reinitialization at neutral-to-slave transition and specifically recommends not resetting TSM SubscribeTrainSetComposition subscriptions. §§9.1.1–2 and p43 describe possible OBU implementation; external role triggers and notifications, not a general permission or executable test. p43 §9.1.3 differentiates non-OBU devices from direct role commands and allows composition request/subscription. CCTV example pp43–44 depicts composition data using GetTrainSetCompositionResponse/ResponseStructure terminology; this is evidence for composition notification semantics in that use case, but not a proven exact callback QName or transport/receipt binding, especially given historical TSM global name. Immediate generic subscription ACK remains distinct per p31. Need targeted identity/backcheck before any separate candidate disposition; do not infer missing ACK mandate from schematic omissions. p44 recommendation for other subscriptions/services to drop and reinitialize after transition is not unconditional reset of the explicitly preserved TSM subscription. Coach-only non-OBU devices §9.1.4 do not need reinit in described context; existing misspelling GetTrainSetCompositon and erroneous TSD attribution are prior DRTRAINSET21-003/002 loci; not a new identity. No active deletion marking apparent in inspected operative clauses.

Actual p49 references Base V2.0 02/2018 and Common 05/2017. TSD-006 V2.1 lifecycle remains comparison/nonaffected for previously reviewed exclusive Common choice, not a new manifestation. Reopen exact cited and selected Common original body including DataAcceptedResponse, not just historical lifecycle types. 

## Boundary and next checkpoint

Incomplete context: pp20,22,40–41,45–48 and relevant earlier figures not visually reopened here, Base/Common independent original-body review not executed yet. No XML tests, new finding registration, XSD/validator/SDK/runtime/workflow/dependency edits, live probes or ai-mem update. Explicit role/operation evidence preserved as source observations, no final obligation class or operation count yet. Accepted30/39,433 recorded/390 reviewed/163 terminal/270 unresolved; historical192, supplemental17 incl4 documentation-only/0 implemented. Continue after exact depth-2 handoff; complete relevant context and normative review before executable standalone module.
