# Phase C — TSD V2.2 correction of included global-element inventory

2026-12-14; PHASE-C-TSD-V22-TRANSFER-39. Failed preparation HEAD 79cd118569377ca5de319a4e949fb78108550182. Exact full schema49258685355 FAILURE; handoff49258685292 SUCCESS. Job151546810893 actual log: standalone V2.1 passes (24 negatives/38 XML/20 scoped); standalone V2.2 step15 fails in verify_tsd22, ValueError: five generic globals, no Enum roots. Run audit checks skipped; upload evidence failure, no artifact. No new standalone negative, XML or scoped control result claimed for failed run. Previous accepted registration/gates unchanged.

## Root cause and correction

The prior V2.2 snapshot incorrectly set enum_global_count=0 and the validator required no direct xs:element in selected Enum V2.2. Exact selected official blob 2a23b512379b18e8f122ac1272cef8229fb86283 was reopened at work branch. Direct schema-level declarations show ELEVEN NetEx Submode elements (not merely named enumeration types). Common V2.2 has five generic roots. Exact service V2.2 has ten globals and twelve group-local elements. Total distinct direct globals across this three-file include closure: 26 = 10 + 5 + 11. The earlier zero-Enum-root statement is explicitly superseded for this V2.2 closure. Not a new normative defect or XSD change. No transfer of the additional eleven into the six-operation inventory or special family count; no conclusion about V2.1 or other profiles without their own exact authority.

| Element | Type | Default |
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

Correction updates only standalone manifest and exact const schema, standalone validator, this evidence report and CURRENT_STATE. Existing selected XSD bytes/authority remain unchanged. Validator now checks all eleven exact names/types/defaults and total closure count, preserves distinction from service operations, and adds exact local group order check. Three additional snapshot negative controls (omitted Enum roots, promotion to operation, incorrect closure count); eleven positive and eleven negative XML tests for included simple roots (unknown is an actual enumeration member in each; deliberately invalid token absent in each selected simpleType). Existing 31 mutations, XML tests and scoped termination/heartbeat checks retained; no loosened gate or exception. XML assertion now reports expected verdict and actual error log. No local execution claimed: new exact runner results required.

## Continuation

Accepted DRTRAINSET-001 unchanged: supplemental16/10 executable/6 context incl4 documentation/0 implemented, historical192. Accepted profile counts remain27/39,421/378/163/258; ordinary96 plus special2, zero probes. V2.2 six independent unresolved rows and two special parameterized families remain staged. No catalog, runtime, XSD, dependency or AI-Memory changes. Verify new exact full schema and depth2 handoff, actual standalone counts and full artifact before catalog integration. Repair further failures without weakening checks.
