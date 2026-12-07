# Phase C — SystemDocumentationService V1.0: Common V2.0 ServiceStartList completion

2026-12-07. PHASE-C-SDS-V10-TRANSFER-21. Parent 608ccbd6cf20895d89515db5c2459b54cda00b13; renderer 47721339861 and handoff 47721339881 SUCCESS on exact parent.

## Independent original evidence

Artifact 16017687170, 129714 bytes, independently computed SHA256 ee6052251f18f7ee8a20836f1f20576f9a9c5920043ca36395a1a85bc3bc5086 matches GitHub metadata; ZIP CRC clean. Manifest COMMON_V2.0, official URL https://www.vdv.de/301-2-1-sds-v-2-0.pdfx, SHA256 23806f025d0412c1b5f9c2ac98ee3cd0c1c08cc97aba4f0dd2eb88c485182088 /946088 bytes matches canonical pin, evidence run 33279811315, 45 physical pages. Exact requested PNG p26, 145439 bytes, SHA256 1e2825a759ee9374d7d3957a991231a004139a22913ed2f9076f81556115cca1, 1323x1871, independent size/hash/full decode confirmed; actual image opened and visually read. Printed and physical page26 agree, footer 02/2018. Raw PDF not locally rehashed.

SDS-specific cumulative nine distinct archives, 75 verified PNG entries / distinct source-page pairs, 72 actual visual page views (four repeated EN service pages), 68 distinct visually inspected source-page pairs.

## Actual list body

p26 §2.46 ServiceStartList, Table46 Description of ServiceStartList: single required repeating ServiceIdentification 1:* of +ServiceIdentification, referring to §2.37. The header describes services available at one device; the row describes all available services. These are source-local descriptions, not an independently proven whole-system completeness or provider support rule.

This confirms the actual selected historical Common V1.0 and later Common V2.0 ServiceStartListStructure: a sequence of ServiceIdentification of ServiceIdentificationStructure, maxOccurs unbounded, default minOccurs 1. The separate ServiceStartStructure has ServiceIdentification and Autostart; the latter is not a member of this list or the selected list item. Prior V2.0 p25 §2.45 Table45 documents the separate type, not a nested list item. Historical EN p106 Table169 and standalone Common V1.0 p18 Table45 already directly confirmed the same list. No discrepancy at this specific list definition, no new ID or alias. Existing CE-022 still controls the nested ServiceIdentification outer Service versus PDF ServiceName discrepancy. No new XML instance test.

Actual comparison Common V2.1 blob 05977c9f86c7c9dd0b48f36a4a4e9be32e94659e was freshly read: both named structures retain exactly the same declarations, including separate Autostart and list item ServiceIdentification. Separate Enum V2.1 blob 311464690ad60749ed8d326217787e4b8ed0b718; no substitution into selected SDS V1.0 or later SDS V2.0 closure. V2.1 documentary list body not yet newly visually inspected for SDS.

## Next bounded step

Request COMMON_V2.1 pp17–20,24–28,30,32,34,36–40 (17 pages), source pin a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32 /1274051 bytes, evidence run33608210402. Actual canonical locators DRCOM10-002 p17 §2.9 Table9, CE-021 p24 §2.32 Table32, CE-022 p26 §2.37 Table37, CE-025 p30 §2.54 Table54 and p32 §2.60 Table60. Prior SystemManagement comparison reports directly support device class p34, service identity p25–27, error enum p36, service names p38, state and history pp39–40. Additional pages are navigation targets for DataVersion, DeviceSpecificationList, Message, ServiceStart and ServiceStartList, MessageType and SystemDocumentationInformationEnumeration; confirm actual body before definitive locators. Prior evidence is navigation/context only, not counted as new SDS visual inspection. After comparison, independent historical architecture/startup/general role and individual operation duty review. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes or new finding IDs. Full gates and checked ai-mem milestone only after accepted transfer.
