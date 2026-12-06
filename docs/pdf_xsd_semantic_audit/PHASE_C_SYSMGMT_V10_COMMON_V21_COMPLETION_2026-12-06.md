# Phase C — SystemManagementService V1.0: targeted Common V2.1 comparison completed

2026-12-06. PHASE-C-SYSMGMT-V10-TRANSFER-20. Parent af0df746031a40795fdd5a9e642dda545f9d96a1. Handoff 47667026041 SUCCESS and pinned COMMON_V2.1 renderer 47667025993 SUCCESS on exact parent. No canonical catalog transfer.

## Original render evidence

Artifact 15994857217; local ZIP size 1429032 bytes and SHA256 95a465528fbc8f053b92585966363d7ed170369d975e6ca2e53f784bc6a663c9 match GitHub metadata; CRC clean. Manifest source COMMON_V2.1, SHA256 a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32 / 1274051 bytes matches canonical pin (evidence run 33608210402). Raw PDF not locally rehashed. All 8 PNG entries verified for SHA256, size and fully decoded dimensions 1324x1871; all eight actual pages visually opened, footer 07/2018.

| Printed page | PNG SHA256 |
|---|---|
|19|03ff5bdefa2fa65fb0295808a1761f63a12f31d4f9f0581e606a0efe908210ea|
|25|ab7b38c41127039e40974f415071f74b56f24d7f321ace3a2c51ed63a357c2fb|
|26|6f5d6e4edea2e59a65f1717348e0918faa53784fd732ee25ee32706ddc99bb4a|
|27|8351cb9e29d2090214b452e086dfc57442edd03f9752934eff6a379e0c0af1d5|
|34|582634d97abf6f3bc3c0a93e05a10b13f8389c10bd0e56966932a727a7845e75|
|38|6f1877bb43ad66122bceb39a31827fc8a7b65b6b046c9c09f744634898f14f04|
|39|a57307546db2b91896936c45abf87b9a098272ff15ff501ff6d34037b48f63b7|
|40|5f5cef7125ad658987f259a62c0d669dce5dad7b24a9511efdaf58ddde010901|

Cumulative preparation (prior checkpoint plus this archive): 23 distinct archives, 162 verified PNG entries, 78 page views / 77 distinct source-page pairs (EN p47 repeat). Targeted Common comparison, not exhaustive publication deep read.

## Actual visible source and exact separate V2.1 blob comparison

Re-fetched actual Common V2.1 blob 05977c9f86c7c9dd0b48f36a4a4e9be32e94659e and Enumerations V2.1 blob 311464690ad60749ed8d326217787e4b8ed0b718; separate comparison only, not selected historical V1.0 authority.

- p19 §§2.15/2.17 Tables15/17: DeviceClass/DeviceID and DeviceSpecification/DeviceState required; matches corresponding exact V2.1 declarations. p25 §2.37 explicitly distinguishes systemwide identity including the device from device-local specification.
- p26 Table37 (continuation of §2.37) prints outer ServiceName with ServiceSpecification type and mandatory Device; executable outer Service instead (existing CE-022). §2.38 Table38 mandatory ServiceIdentification and ServiceState; §2.39 Table39 item 1:* with device-local ServiceSpecificationWithState type rather than exact V2.1 ServiceIdentificationWithStateStructure 0:* (existing CE-018/019). p26 §2.40 Table40 explicitly assigns Autostart to DeviceManagement, not SystemManagement, where applicable; not independent provider operation duty. 
- p27 §2.42 Table42 mandatory ServiceName/IBIS-IP-Version and German explanatory text requires device context for systemwide identity. §2.43/44 Tables43/44 device-local specification/state distinct from system-level identity; Table44 prints 1:* vs exact V2.1 ServiceSpecificationWithStateStructure item 0:*; no new identity or runtime scope decision in this checkpoint. 
- p34 §3.4 Table68 lists 14 DeviceClass values incl MultiFunctionalDisplay, matching exact V2.1 enumeration, not selected V1.0.
- p38 §3.21 Table85 lists 22 ServiceName values matching exact V2.1 enumeration including PassengerCountingService, SystemManagementService and SystemDocumentationService. Publisher remark after Table85 again explicitly states PCS missing in Enum V1.0 and recommends manual addition if needed, as V2.0 p36 already did. This corroborates existing missing-PCS context; not permission to change historical XSD or infer a new scope/diagnostic. No SystemMonitoring successor alias.
- p39 §3.22 Table86 lists defective/notrunning/running/starting/standby; exact V2.1 enum has the same five values (different declaration order irrelevant to membership). V2.0 same value set; selected V1.0 still lacks starting per previously verified declaration. No starting-specific publisher repair instruction on these pages. Candidate discrepancy remains independent of missing-PCS note; full historical boundary and executable review not performed.
- p40 §4.2.1 version history states addition of PCS and three video services in V2.0; corroborating context only, actual body p38 and V2.0 body p36 control locators. §4.2.2 mentions readyForShutdown added in V2.0, consistent with earlier V2.0 and V2.1 body comparisons. History does not itself establish full starting boundary.

No XSD, finding registry, runtime mapping, alias, probe, or operation catalog change. No new XML execution. Prior targeted Common V1.0/V2.0/V2.1 source comparisons complete for current transfer preparation, not exhaustive Common audit.

Next: locate and inspect exact pinned Base V2.0/V2.1 startup/system-presence and general-convention pages, reusing verified artifacts where available. Distinguish exactly-one running historical system presence from six individual operation duties and two conditional families. Then independent module/catalog/shared-model transfer and full gates. Counts unchanged 10/39,223/189/161/62,47 groups,192 IDs,0 automatic probes; ai-mem only after accepted milestone.
