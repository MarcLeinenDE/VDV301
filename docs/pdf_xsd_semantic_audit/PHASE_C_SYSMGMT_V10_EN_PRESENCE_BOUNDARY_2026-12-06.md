# Phase C — SystemManagementService V1.0: original EN system-presence boundary

2026-12-06. PHASE-C-SYSMGMT-V10-TRANSFER-20. Parent b6566b34d477ecc37c9f38a16347db32e4c35e7d. Handoff 47681607413 and pinned EN renderer 47681607436 SUCCESS on exact parent. Evidence checkpoint only.

## Original render verification
Artifact 16000942921, 769190 bytes, locally computed SHA256 c0444ea4047580a35d9127142ac61c8bb562cfd61f6a17cc545cdcaf5dc134bf matches GitHub metadata; CRC clean. Exact source VDV301-2_V1.0_EN, official https://www.vdv.de/301-2ses.pdfx, 135 physical pages (printed footer denominator 134), pin e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 / 2403598 bytes, evidence run 37895410420, checked against canonical registry. Raw PDF not locally rehashed. All 3 PNGs independently matched size, SHA256, decoded dimensions 1323x1871 and fully loaded; each opened visually at full page resolution.

| Printed page | PNG SHA256 |
|---|---|
|40|e5781e8949ce93468f36ca3790014e5f027e82ad320f480b3c9cac2eb9b12871|
|41|069a2cefe95899dafb4708fd82c1c7a075175e5b57f58d6f5b179fa98fda88fd|
|42|ab06ccb1a21ae592d0aa0ca26309cd90d71699333ff89e22c81788d5e7ff9d5b|

Reused locally available archive 15421165680, run 46505659996, SHA256 80650b44fa62e6ee950a15a72571a9c99f662d1ae13402c472ba7a0ee2eda1fb, CRC clean; all 25 PNGs rechecked against manifest and fully decoded. Actual p43 re-opened, hash 3836aba64059398f8abb69979fd9ad51a6daa502a88cf30ceb29a17668eaedc9. Reused archive and repeated p43 do not add new unique archive/PNG/page counts. Cumulative preparation 26 distinct archives, 204 PNG entries, 121 actual page views / 119 unique source-page pairs (EN pp47/43 repeated).

## Original visible scope
- p40 preceding §7.1.3: examples allow different functional tasks (three passenger counters) and concurrent service versions (CIS). Immediately after examples the text expressly singles out SystemManagementService as a special case, only once in the entire IBIS-IP system, exactly one IBIS-IP version. No static-assignment exception stated in this context.
- p40 §7.1.3 distinguishes system configuration from client dependencies, which are implementation-defined; first matching service found via DNS-SD. Not a grant of permission to omit central management.
- p41 §7.1.4 and §7.1.4.1: functional identification for system configuration/start, technical identification for actual communication. SystemManagement assigns functional to technical device identities and is the only service described as monitoring/managing devices or mapping identities. Other clients use discovered technical service identities; that separation is not an explicit omission permission.
- p42 continuation of §7.1.4.2.1: parallel service versions allowed generally, SystemManagement expressly excepted. §7.1.4.2.2 technical identity address/DNS name, service name, port, optional path. Distinct version ports/paths do not waive special maximum-one rule.
- p42 actual §7.2 The System Start Concept begins directly with two-stage startup, start and publish services; p43 completes list (connect and execute tasks), then describes automatic startup of three base service kinds and central management controlling second stage. The actual introduction has no limiting static-assignment paragraph or boxed omission note comparable to later Base V2.0 pp67–68 and V2.1 pp68–69.
- p43 actual §7.2.1.1 expressly requires after all devices/automatic system-relevant services started: exactly one DMS per device, exactly one SDS on one device, exactly one SystemManagement on one device, no additional instance. Manufacturer-specific startup configuration decides host, not whether the complete described system may omit both services. Example is illustrative; explicit requirement precedes it.

## Boundary assessment
Within checked original EN 2014 system-configuration/startup context, the exact-one requirement is explicit and the later static-assignment omission exception is not present. This is a scoped negative comparison of corresponding body passages, not a claim of exhaustive absence throughout every page or other VDV publication. Do not retroject 2018 permission to this edition. Original DE 2016 still independently unresolved, including its preceding introduction. Do not yet label a first introduction edition or collapse DE/EN into identical authority. No inference that all six individual provider operations are mandatory from presence alone. Preserve two conditional families and exact selected XSD; later document duty context is not schema substitution.

Next: pinned DE V1.0 pp41–43, compare immediately preceding startup introduction with EN and later Base V2.0/V2.1; reuse previously reviewed DE p44 and service details. Then determine source-specific presence and separate individual obligations and shared group rules; integrate independent module/catalog/shared model only after complete review. Counts unchanged 10/39,223/189/161/62,47 groups,192 IDs,0 automatic probes. No new XML tests, aliases, XSD, finding, runtime or catalog changes. Full gates and ai-mem after accepted milestone.
