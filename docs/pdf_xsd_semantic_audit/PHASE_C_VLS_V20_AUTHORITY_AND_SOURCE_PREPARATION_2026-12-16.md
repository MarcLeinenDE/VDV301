# Phase C — VLS V2.0 exact authority and original-source preparation

2026-12-16; PHASE-C-VLS-V20-TRANSFER-45. Starting terminal HEAD 1980b9eb63be510898c608b0407c5da43f822b37; final VDS schema49825093793/job153517754705 and independent depth-2 handoff49825093863/job153517755168 SUCCESS as recorded in preceding checkpoint. All four actual VDS ZIPs17004925322/17005487392/17011771283/17012784571 rechecked locally this cycle: actual SHA256/size/CRC clean, each27 CSV exit codes and27 status files0. Final archive17012784571 SHA256 5a2d7f8875d9d83066c291f29f659285fb7de9fb347ceacd7b22ea6351cbbda1,115748 bytes. Archived EV-103 log485 OK lines including compile/fixture checks; PASS. ai-mem milestone F-20261216-002 PR1281 merged d48305c07e8ace2e1e5a9d1b17c6d107d3c4518a, three files read back; cleanup issue1282 pending. No new VDS findings or runtime tests.

## Exact executable authority

Official tag VDV-301-2.0 independently resolves to f2569a91f0a7c737a0ca7c0280b28ad223d7ee08. Exact working HEAD and tag contents AND Git blob IDs match for all three files:
- IBIS-IP_VideoLiveService_V2.0.xsd d8c52f5de9ef3f5915524fef12da11eabf0ca041
- IBIS-IP_common_V2.0.xsd 8608e3dcd665c197c34da7f6ec6af5a3758da164
- IBIS-IP_Enumerations_V2.0.xsd 27e3c183b00381d959622d13c10543123af8eef6.

Service includes Common and Enum; Common includes Enum; Enum no includes. VLS service is listed in official root authority. Reopened exact official V1.0 release tree f5b53785f703e898632603eec3bfa3555a79fdba (13 paths,12 XSDs, no VLS service file); prior VLS-001 separately verified all 12 contents and exact-name history. No new global absence claim or new catalogue search. V1.0 strict authority gap remains historical, no V2.0 substitution.

One service global and identically named local group element VideoLiveService.ListAllLiveStreamsResponse; no request root. Response outer choice of one-or-more ListAllLiveStreamsData or one-or-more OperationErrorMessage (not empty, not mixed branches). Each nested LiveStreamData is exactly one of14 members, not a 14-member record. Exact enumerations Connected/NoSync/NoETHConnection; MJPEG/MPEG4/H264/H265/unknown. No service-specific subscription roots, control XML roots or automatic probes. Do not equate root count with operation count or infer transport/media availability. Need independent applicable conventions before duty disposition.

## Historical identities and initial visible-body review

Reopened canonical VLS-001–005 semantic records and exact VLS-001/002/004/005 locator reports; VLS-003 identity from canonical record and existing verified memory. VLS-001 authority gap V1.0; VLS-002 official V2.0 executable nested compositor conflict; VLS-003 wrong DE foreword part number V1.0 only, corrected V2.0; VLS-004 wrong service name in start/stop prose, both editions, no XML control/alias; VLS-005 incomplete choice notation, not negative cardinality. Existing EV103 evidence retained, no fresh XML execution. No new finding or identity decision yet.

Actual original VLS2 physical/printed p36 (§3.5 Table5, §3.5.1.1 Request, §3.5.1.2 Table6) visually opened: only ListAllLiveStreams, no request data, response structure; outer shared -1:* cell, wrong Table3 reference retained as separate historical observation (actual Table7). p37 Table7 visually opened:14 fields,12 ordinary1:1, two -1:1 (CameraCurrentState,VideoCodec), no visible a/b pair; no visible struck-out members on these tables. rtspURI description explicitly includes required login data in address; SDK privacy/security design must avoid emitting actual credentials in logs, examples, advisories or memory. This is a future safeguard requirement, not a current runtime implementation or new finding. p38 Tables8/9 visually opened, exact eight enum values above, no struck-out entries. No other fresh visual pages in this checkpoint.

## Exact original-source availability

VLS_V2.0 (VDV301-2-11,08/2019, DE/EN) registry URL https://www.vdv.de/301-2-11-sdes-v2-0-video-live-service.pdfx, pin33203673347 d75a543c138f21c4ad370925ca7f306bcde7d692ce793ddc1d51bdcf6032787b /1218788 bytes /45 pages according to exact render manifests. VLS_V1.0 pin33197955036 f535673427ff8f495102e1fc7723ca157408949b981572c4342b862f6d9c2a3c /1166329 bytes /49 pages. Actual ZIPs downloaded after exact run/artifact associations verified. Actual size/SHA256/CRC, all17 PNG sizes/hash/dimensions/PIL verify+full decode checked; 10 unique VLS2 pages and6 VLS1 pages. No fresh raw PDF download or local raw hash; original manifests record verified raw source retrieval.

| Run / artifact | Source/pages | Actual ZIP bytes / SHA256 |
|---|---|---|
|46273220276 / 15315575244|VLS2:1,4,8,33–36,40|1544186 / 5eb060682eaf00c9932eada65b6177c48d05a323b7679407b5c965495127c083|
|46275111187 / 15316100074|VLS2:36–38|386706 / 3420df1499b739d5fab586ebbb9328357a240c42e7e08f7f76195424512a0e52|
|46273027981 / 15314776920|VLS1:1,4,7,36,39,44|627199 / a19c6f3228446a6ec7716b93963c9aa8786caf1ef56eec99a55a27995e8509ae|

Request remaining35 VLS2 pages 2-3,5-7,9-32,39,41-45 through existing deterministic pinned renderer (no CI workflow/dependency change). Full45 page visible review still pending (3 freshly reviewed,42 remaining); verify new exact renderer/handoff, ZIP manifest/source pin/PNG integrity, then independently review full document including figures, version history, references, revision marks, protocol boundary, business logic and applicable Base/Common conventions. Reopen VLS1 historical originals for any new version/identity disposition; no analogy from VDS/VRS. Verify independent support duty and whether any family rule applies before standalone module. Accepted33/39,449/406/169/280,101 ordinary+4 separate families,192 historical,18 supplemental incl5 documentary/0 implemented, zero probes unchanged. No XSD, SDK, registry, runtime, workflow or dependency modifications; render request and report only with recoverable state.
