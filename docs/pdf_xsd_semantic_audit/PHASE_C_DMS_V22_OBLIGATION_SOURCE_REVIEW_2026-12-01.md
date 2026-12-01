# Phase C — DMS V2.2 normative source review, intermediate evidence
Date 2026-12-01. Parent feb93809995500b618403744fcf29a3126875b07; handoff 46591427264 and pinned render 46591427279 SUCCESS on exact parent. No normative row promoted in this intermediate commit.

## DMS missing body pages verified
Artifact 15459785725 ZIP SHA256 d985dff63e52756234d49df626de52993994c1469140f8310d3f7e6997069cb9 matches GitHub digest; CRC clean. Manifest DMS_V2.2 source 72cef70072e5f586ba57e7886657b1808a87ec7a6c4f39a519263105eb83f97e, 1173719 bytes, 36 pages. All five PNGs independently checked for size, dimensions 1324x1871 and SHA256, then visibly inspected:
- p13 b742bdef5722d6794e6e06956db3eeac0253ba86ab0b83229d14b1e7dd3d0a3e
- p17 ded421eec6579ca4a1635a54b9618c38d912eb260d94118b15b6ad8c8390172f
- p19 e8b80be432f161601d1349bf36d18fa1240b2fe406eae8d7cd766af2177b327f
- p20 33c228f80348ca0b5f4c008c22bc74ce13334329171c845201e318d2e893fd0b
- p21 6211ca501654997f5aba027c1f5d77124fbc6449240027e02b804af381d18993

DE p13 §2.1.1 Update-Prozess and EN p17 §2.1.1 Update Process agree on controller duties: continue after UpdateAccepted, poll RetrieveUpdateState every 1–5 s, invoke RestartDevice if DeviceRestartRequired, default shutdown wait 10 s and reconnect wait 5 min, resume state polling after reconnection, FinalizeUpdate on other status, repeat on DownloadUpdateFileFailed, report result to manager. DE p13 preceding text additionally specifies restart at least after update completion and initial UpdateRunning after such restart. Distinguish interval bounds from default wait times, controller duty from device capability. No live probes authorized. p17 §2.2 Tables 2/3 GetDeviceInformation response choice, p19 §2.6.2 Tables 6/7 and §2.9.2 response table (caption Table 8 on p20), p20 §2.12.2 RestartDevice explicitly uses DataAcceptedResponseStructure, §2.13.2 response table (caption Table 10 on p21), p21 §2.16.2 Tables 12/13; subscription sections refer to Common structures. p20 Table 9 literal ErrorMessage 10:* and p19 singular prose reference retained as historical audit context, no new finding identity.

## GC V2.2 exact original
Reverified archived raw PDF from 9892036202, SHA256 96cf4a146e0c7bfc12eb21a5701d73ed3c570d7689c9f738450cc783206af051. Fresh local PyMuPDF render at scale 1.6; newly inspected:
- p42 8f41d7e181caeb23b80408fa12d03754954ba98e3d8e16b3b9027dae24ceccae
- p43 05214e18218239f85c916894fd6d2d2f86a16fdf19169d6cdaf19156bd4bbe61
- p49 1a0d2e93f1e6dbb6d13263d13a716cc3c9d533c743b34ee669f099aa2f330450
- p50 a0f31a252b20e52cf1c7694ea63a69bc4e03f4f455a86f1d5f537b15020c9426
- p51 9991fec99378152e36fac52654b2893d01dd1e725cec398c5868282dced596f7
DE pp42–43 §§4.3.2/4.4 and EN pp50–51 distinguish transport error, malformed request XML with free-text error, data quality/error code and response choice. No universal unsupported encoding proven. EN p49 continuation of §4.1.3: reciprocal subscription/get/unsubscribe and conditional heartbeat monitoring; §4.1.4 distinguishes current data vs specific retrieval. No history subscription synthesized.

## Common V2.2 pending pinned fallback
Official PDF native navigation identifies p9 IBIS-IP.string-related datatype context (actual string p11), p18 §§2.9/2.10 Tables 9/10, p32 §§2.54/2.55, p34 §§2.60/2.61, p38 §3.11, p48 §4.3 history. Live screenshot p18 returned visible body; pp32,34,38,48 cache miss. Request pinned pages 11,18,32,34,38,48 (exact pin 85168c2012e81a9a2186c98859f04f959d783b5e33b631104a1b90b29fceb203). Do not conclude unique unsupported representation until Common original and exact XSD contexts checked. Remaining DMS/GC/architecture applicability review and per-row classification pending. Counts unchanged, no XSD changes, no device communication.
