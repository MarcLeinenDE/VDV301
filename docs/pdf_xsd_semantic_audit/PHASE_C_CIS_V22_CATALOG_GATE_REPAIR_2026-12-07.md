# Phase C — CIS V2.2 catalog gate repair

2026-12-07. PHASE-C-CIS-V22-TRANSFER-25. Failed integration HEAD 2983021b9aa45f5618b26b6428069864479cc11c. Handoff47936819154 SUCCESS, schema47936819083 FAILURE. Exact artifact16110593945 independently downloaded, 99190 bytes, SHA256 5c4e3832c3e9b9825193d6418dd3526cafe2f1cae8c9de16c9d96a37170b2917 matches GitHub metadata, ZIP CRC clean. Actual validation_status.csv 26/27 checks pass, canonical service_operation_obligations_v0_2 exit1; service_operation_obligations_v0_2.log traceback verify_cis22 line72 "exact service and Common globals". Earlier DMS standalone suite passes (6870 inventory assertions,109 negative controls,6884 condition evidence combinations). Catalog did not reach new control execution. Do not treat 16 profiles as accepted.

Root cause: newly adapted validator retained predecessor assertion no Enumerations global elements. Exact selected official Enum V2.2 blob 2a23b512379b18e8f122ac1272cef8229fb86283 contains eleven top-level NeTEx submode elements, in this order:

|Global element|Type|Default|
|---|---|---|
|RailSubmode|RailSubmodeEnumeration|unknown|
|CoachSubmode|CoachSubmodeEnumeration|unknown|
|MetroSubmode|MetroSubmodeEnumeration|unknown|
|BusSubmode|BusSubmodeEnumeration|unknown|
|TramSubmode|TramSubmodeEnumeration|unknown|
|WaterSubmode|WaterSubmodeEnumeration|unknown|
|AirSubmode|AirSubmodeEnumeration|unknown|
|TelecabinSubmode|TelecabinSubmodeEnumeration|unknown|
|FunicularSubmode|FunicularSubmodeEnumeration|unknown|
|TaxiSubmode|TaxiSubmodeEnumeration|unknown|
|SelfDriveSubmode|SelfDriveSubmodeEnumeration|unknown|

Corrected exact independent structural assertion, manifest and closed schema packaging record, two added negative controls (removed global and changed default); not relaxing gate. Service10 and Common5 actual roots unchanged; Enum roots not CIS operations, no synthetic adapter or callback. Exact selected XSDs, historical findings, other service modules, subscription groups and all operation dispositions unchanged. Expected catalog pending16/39,316 recorded,282 reviewed,163 terminal,153 unresolved,75 groups,9 excluded,5 unpaired Gets,550 negative controls (58 CIS2.2,41 catalog,51 group),10209 fixtures,16 nontriggers,192 IDs,0 automatic probes. No local Python execution, no new XML instance tests, no live actions, no Memory update. Preserve failed run and previous accepted15/39 until full regression and final handoff green.
