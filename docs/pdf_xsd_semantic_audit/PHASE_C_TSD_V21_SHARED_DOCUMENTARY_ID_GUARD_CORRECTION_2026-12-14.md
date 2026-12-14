# TSD V2.1 shared documentary identity guard correction — 2026-12-14

## Failure and recovery

Exact parent `4e1438239dccae99e1ac008bdd0714f99b133c4c`: [schema run 49384771808](https://github.com/MarcLeinenDE/VDV301/actions/runs/49384771808) failed in job 151992725206, step 14, line 96 of the TSD V2.1 validator, `ValueError: documentary evidence IDs`. The real job log was inspected. Step 18 artifact upload also failed because audit-results/ was absent after the early abort. [Handoff 49384771761](https://github.com/MarcLeinenDE/VDV301/actions/runs/49384771761) succeeded on the same HEAD. This is a deterministic check failure, not a transient runner or XSD failure.

The TSD-006 extension deliberately retains one identity but expands its exact service label from TrainSetDataService to TrainSetDataService / TrainSetInformationService / TrainSetManagementService. The historical TSD V2.1 guard selected only entries whose service label equaled TrainSetDataService, so it dropped TSD-006. The V2.2 guard tests documentation IDs by existence, and TSI V2.1 does not filter this registry by service. The V0.2 catalog explicitly pins the TSD V2.1 validator, so update that pin only with the replacement blob.

## Corrective scope

- Require exact whole service-name membership, exactly two associated IDs, no duplicate record or duplicate service membership. Preserve TSD-005 TSD-only and TSD-006 exact three-service membership. The shared label is not a version-scope rule; V2.1 lifecycle remains comparison-only per the unchanged finding.
- Seven new negative fixtures: missing TSD membership, lost TSI/TSM membership, substring alias, unexpected service, duplicate identity, extra TSD identity and duplicate label. Existing positive registry check and 24 manifest negatives, 38 XML controls, 20 scoped fixtures retained. Expected standalone negatives: 31 (not yet executed). The integrated catalog invokes the same controls.
- Old validator blob f50f0d828c25c157db006c524f7ff0058346029a; corrected blob 76bb50d344160e6b530baf8b3289a8138c8afabc. Manifest and manifest-schema blob checks unchanged. No XSD, obligation, runtime, registry, workflow or dependency change.
- No new identity, historical192, supplemental17 including4 documentation-only, 0 implemented; catalog accepted29 profiles/430 operations, 163 terminal and267 unresolved, 0 probes. No fresh PDF review or new normative claim in this recovery.

Full gate and handoff pending; no new progress credit until actual logs/archive and successful gate are verified.
