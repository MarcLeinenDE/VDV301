# Phase C — TSM V2.2 original TrainSet body review

2026-12-15; PHASE-C-TSM-V22-TRANSFER-43; exact parent 0a6ba226ce31aefede12415e81a992ad01bce9d5. Preparation depth-2 handoff49633497999/job152860722384 SUCCESS, actual log inspected.

## Actual source integrity and visual scope

TRAINSET_V2.2 source pin33239594518, SHA256 c1946694a1809933a9a4a23adff1c551effdb0a2fbc6a7f7f68faec0b0c7bd6e, 1744296 bytes, 54 pages. Three actual archives downloaded; local SHA256, CRC, source manifest identity/hash/size/page count, all 54 distinct PNG byte lengths/hashes/dimensions/PIL verify and full decode checked. Run artifact listings independently re-fetched, matching digests and sizes. No new raw PDF download or raw PDF rehash; no OCR. Twelve pages actually visually reopened (27–32,41,44–46,51–52); other42 technical integrity only.

| Artifact / run | PNGs | Actual ZIP SHA256 |
|---|---:|---|
|16728817462 / 49240253004|35|7f2c8fd59df284ea8d50a47d849df547ad57e0c44ee42d462cb4671628395860|
|14922903550 / 45402521643|9|6e9fa8bbde483cb23c3548541c1a29ee4c012248980e547204d1610a6a37cf1f|
|16720778011 / 49222151330|10|da8ba8cbcf1965492a537aca8567aa7ded0bd5c608e55b8d067e0c3725c55852|

| Visible printed page | Actual PNG SHA256 |
|---|---|
|27|8469e943a949eba58e6fbd5977a87dd72b09396b29061788eaccc352b580d8af|
|28|fa63c6fa223da7e6ec5cef9a174d45a4ada569a124b81ffdb765897e2542440c|
|29|64c4a52d153aa36ce8e543973faa70607cc5e23b889ee53383987cb6d490a34c|
|30|cf3c64bb06f8e332b0ad663f5b67cb101432068838925491a2422ceabcfedd41|
|31|f943094a9017c9ff85c96fad24bcd84080c9be52ac4a11e18365037e0a9ebce7|
|32|ba22f1d7cc042b40554585e11903275a2274904cc0a92a2dba4ebaa6909ec202|
|41|2fb137a1c4f56ba4fe6a0c4e272d96a88198216f8c4f1cd2219862f8cb192f65|
|44|8cbca3b18d79d27553e8bb48c85c94197f4eefba768b16ecf9ddd920db2ac976|
|45|a0ee3bd79cb999957f6e505721087291de679a5c44b0809c230696d160091d67|
|46|2723da34cbce712dfabc1b3c234a3706607da79ae70476c809c6780f0bbe509b|
|51|af8a3b3ea5b655198fa94a39afa423e1cfde38b0424340ce4bd4ebd39125dce2|
|52|e5ddb9cc04d5e45ba29203e9e3c360e4a3318bb8505af1d863b29223b5d3c3c7|

## Independent visible body results

- p27 §5.1: purpose is OBU activation-state coordination. Master/slave/neutral roles depend on cabin activation; two active cabins in one coach prohibited. SetSlaveMode and SetNeutralMode are commands, not passive queries. Use of TSM to communicate state changes recommended in contrast to possible TSI information; timing may depend on operational circumstances. Do not equate this recommendation with waiver of independently specified provider obligations.
- p28 §§5.2–4: each OBU participating in trainset IP network must provide TSM there only. HTTP service, DNS-SD per Base; example port/target not defaults. Multicast and sntp-server TXT information not required. p41 §7 requires ServiceName_CoachX_ naming on trainset network; manufacturer/device suffix recommended, not required. No payload field or support inference.
- p29 §5.5 enumerates exactly five operations; lifecycle table cells blank but p32 §§5.5.4–5 explicitly prescribe generic request/response structures. §5.5.1 slave provider/master caller, master coach number transmitted, address assignment purpose. p30 exact illustrated SetSlaveMode request CoachNumberOfMaster and immediate DataAcceptedResponseStructure, role-specific response root. §5.5.2 former master informs slaves, text states it changes neutral after slaves, request without transmitted data; p31 exact immediate response declaration. Compare p27 and pp44–45 externally triggered neutral wording: do not infer precise universal atomic transition ordering or timeout/authorization protocol from examples; preserve wording and scope. No live invocation or probes.
- p31 §5.5.3 independently specifies GetTrainSetComposition provided by all trainset OBUs, latest composition must be supplied by slave OBUs. Asking master is an example, not mandated mechanism. No request data. Same TSI response type, distinct provider and corrected TSM global name. Lower diagram retains flat fields despite shared selected XSD repeatable SingleCoach. Reconfirms TSM-003, not a second ID. TSM-002 local group mismatch from verified XSD; TSM-001 correction boundary confirmed by bilingual p51 §11.1.2. p51 §11.1.1 no functional upgrade; technical correction explicitly enables multi-coach transmission and renames TSM root. No assumed additional correction.
- p32 generic lifecycle binding explicitly stated; p52 dated Common05/2017 reference and Base V2.0 02/2018 confirmed. Retain TSD-006 existing shared reference identity; compare independently with contemporaneous Common2.2 and GC2.2 next. No unconditional support/receipt inference from lifecycle table.
- p44 §9 requires communication reinitialization with role changes; generally recommends reinitialization on neutral-to-slave, specifically recommends preserving TSM SubscribeTrainSetComposition as anchor. pp45–46 §9.1.3 example shows composition notifications to CCTV on role changes, including while OBU1 becomes slave; supports functional notification context, not exact callback QName or receipt obligation. p46 recommends dropping/reinitializing other trainset subscriptions after neutral-to-master/slave; coach-only devices do not need reinitialization in that described context. No global mandate to reset or persist all subscriptions, no exact retry/cadence. Existing DRTRAINSET21-002/-003 p46 service attribution/typo retained, no alias or new finding.

No visible active deletion marks at inspected loci. Preliminary source-supported conditional role/participation scope, exact transport and independent baseline decision still require independent Base/GC/Common body comparison, including family implications, error/heartbeat/ACK boundaries. No new XML runs, new normative closure, findings, XSDs, runtime, dependencies or CI changes. Accepted31/39,438/395/166/272, historical192, supplemental17, zero probes. Evidence-only gate_pending checkpoint.
