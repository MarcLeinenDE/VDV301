# SDK audit completion roadmap — 2026-09-21

Status: **canonical post-classification work plan**.

Purpose: preserve the remaining work after the completed 192/192 semantic finding classification and prevent the runtime-mapping, source-location, capability-conformance and later remediation tracks from being conflated or forgotten.

## Non-negotiable boundaries

1. The existing 192-finding semantic audit remains the canonical finding baseline.
2. The current Known-Issues runtime-mapping review is **not replaced** by the new field-test requirement.
3. Selected XSD authority remains normative for payload validation. Known-Issues knowledge may explain a result but must not silently change VALID/INVALID.
4. Historical service/version semantics must never be back-applied from later versions.
5. Candidate/integration material must never be presented as official release authority.
6. No upstream VDV issue/PR or documentation-error report is authorized merely because an internal finding exists.
7. Every external-facing correction must pass the stricter External-reporting gate in `FINDING_EVIDENCE_GATE.md`.
8. The additional service-operation obligation requirement originates from a field test of the frozen legacy VDV301 ServiceTool. It is a **new audit/SDK requirement**, not part of the original 192-finding classification, and must not rewrite existing findings without independent revalidation.

## Finding evaluation and manufacturer-protection rule

Every finding must continue to carry a **substantive technical assessment**, not merely a validation symptom.

The semantic classification remains authoritative for describing what kind of discrepancy was found. Depending on the evidence, findings may remain classified as, for example:

- confirmed or likely documentation/PDF defect;
- confirmed or likely executable XSD defect;
- cross-artifact mismatch;
- semantic contradiction;
- intentional design / non-defect;
- version-routing or release-authority problem;
- stale example/diagram/operation inventory;
- unresolved/undetermined where source attribution is not proven.

The auditor must continue to decide whether the observed difference is actually a defect, an intentional VDV-301 design choice, a historical compatibility constraint, a documentation-only problem, or an implementation/test-harness misunderstanding. Familiarity with the VDV-301 model may guide hypotheses, but the terminal assessment must remain evidence-backed and must pass the Finding Evidence Gate, including an active disproof attempt.

Manufacturer-protection rule:

- never attribute a VDV documentation/XSD inconsistency to a manufacturer;
- never attribute a test-tool/version-routing error to a manufacturer;
- never treat an optional, conditional or version-inapplicable operation as a missing mandatory capability;
- a provider is required to implement the exact selected official XSD, including historical typo-like identifiers or structures, because that XSD is the executable source of truth for that profile;
- if a manufacturer payload violates the selected official XSD, the conformance result is **NOT PASSED / INVALID** even when the audit has independently classified the relevant XSD token or structure as a known or likely VDV defect;
- a Known-Issue explanation never downgrades, waives or converts that failure into a pass. It only explains why the required XSD spelling/structure may look surprising or conflict with documentation/history;
- in such a case, the SDK must report both layers separately: **manufacturer payload versus selected XSD = failed** and **known VDV documentation/schema issue = explanatory context only**;
- if source attribution is not proven, present the result as an unresolved/cross-artifact discrepancy rather than assigning blame.

XSD authority rule:

The exact selected VDV XSD profile is the executable source of truth for payload validation and therefore controls PASS/FAIL. A provider must implement that exact profile, including typo-like historical identifiers if they are present in the authoritative XSD. Audit knowledge may classify a schema token as typo-like, historically corrected, semantically questionable or likely defective, but it must never change the conformance outcome, silently normalize, alias, rewrite, accept or reject XML contrary to that selected XSD. A later VDV correction changes only the profile/version in which it is authoritative; it is not back-applied automatically to historical profiles.

SDK explanation goal:

For every triggered known issue, provide as much verified context as possible, including:

- what was observed;
- exact service/version/profile;
- whether the discrepancy is attributed to PDF/documentation, XSD, cross-artifact semantics, history/provenance or remains unresolved;
- why that attribution is justified;
- strongest plausible alternative explanation checked;
- actual validation effect;
- what the provider is expected to do for the selected profile;
- whether a later version corrected or changed the behavior;
- exact source locators and evidence;
- clear separation between a provider defect, a VDV artifact defect and a tool/test limitation.

## Phase A — complete the current Known-Issues runtime-mapping review

Current frozen state at roadmap creation:

- branch: `dev/schema-integration`
- HEAD before roadmap persistence: `e3b5db47c6ea57f7ca2ba131c4c65d7b2ecf5998`
- reviewed: 61
- candidate: 17
- not_designed: 1
- not_applicable: 113
- implemented: 0

Required work:

- review all 17 remaining `candidate` findings in small service/version blocks;
- resolve `DRTIME10-002`, the sole `not_designed` finding;
- preserve the existing review pattern: exact authority -> evidence/disproof -> read-only gate -> persist -> closure/consistency gate -> cleanup;
- do not implement executable runtime matchers during this phase;
- do not mutate XSDs.

Completion gate:

- `candidate = 0`;
- `not_designed = 0`;
- every one of the 192 findings has a terminal runtime-mapping disposition (`reviewed` or `not_applicable`, unless later explicitly implemented);
- deterministic runtime-mapping generation and all root-XSD checks remain green.

## Phase B — source-locator completeness hardening

Reason: many findings already contain exact PDF pages and XSD identities, but locator precision is not yet uniform enough for final SDK diagnostics or external VDV reporting.

Create a machine-readable source-locator layer or schema extension. For every SDK- or reporting-relevant finding, record the exact applicable locator or an explicit reason why that source class is not applicable.

PDF/document locator minimum:

- document/source ID;
- service/document version;
- byte-pinned SHA-256 where available;
- physical PDF page;
- printed page if materially different;
- section/subsection;
- table/figure/footnote where applicable;
- literal identifier or semantic subject being cited;
- authority class.

XSD locator minimum:

- XSD filename;
- exact Git blob/immutable identity;
- schema/service version;
- authority class;
- component kind (global element, local element, type, group, enumeration, annotation, compositor, etc.);
- exact component name;
- stable component path / XPath-like semantic locator;
- line number only as optional convenience, never as the sole locator.

External-standard locator minimum when applicable:

- standard/RFC identity and edition;
- section/clause;
- role in the finding (normative dependency, terminology, protocol context, etc.).

Rules:

- do not require both PDF and XSD for findings where one source class is genuinely not applicable;
- do require an explicit `not_applicable_reason` rather than silent absence;
- a source-locator audit may expose an old finding problem; any correction must follow the existing regression/correction trail rather than silently rewriting history.

Completion gate:

- every finding eligible for SDK explanation has enough direct locator data to generate a human-readable citation without reverse-searching old evidence files;
- every remediation candidate has exact direct locators for all decisive competing sources;
- no `sdk_ready` / later `remediation_ready` state without locator completeness.

## Phase C — service/version/operation obligation matrix

This is the additional field-test requirement discovered from the frozen legacy VDV301 ServiceTool.

Purpose: distinguish **whether an operation must exist** from **whether an applicable operation's payload is structurally/semantically correct**.

Create a separate canonical manifest and schema, conceptually:

- service;
- exact service version/profile;
- operation;
- interaction direction / role;
- obligation state;
- condition, if conditional;
- exact normative authority and source locator;
- XSD operation-inventory linkage as structural corroboration only;
- expected unsupported response semantics where specified;
- probe safety / side-effect policy;
- review/evidence state.

Obligation states:

- `MANDATORY`
- `OPTIONAL`
- `CONDITIONAL`
- `NOT_APPLICABLE`
- `UNRESOLVED` only during audit; forbidden at the manufacturer-conformance release gate.

Normative rule:

The XSD may establish operation names, request/response structures and executable inventory, but **must not by itself be treated as sufficient authority for MANDATORY/OPTIONAL/CONDITIONAL support obligations**. The exact service-version documentation is the primary authority for those obligations unless the specification explicitly delegates otherwise.

Runtime consequences:

- `NOT_APPLICABLE`: do not issue the normal audit request; no manufacturer finding.
- `OPTIONAL`: absence / specified OperationNotSupported equivalent -> `OPTIONAL_NOT_SUPPORTED`; no manufacturer finding.
- `CONDITIONAL`: evaluate the documented condition first; only when satisfied may absence become a conformance issue.
- `MANDATORY`: absence may become a manufacturer/conformance finding only after transport, discovery and test-harness causes have been excluded.
- `UNRESOLVED`: fail closed; no automated manufacturer verdict.

Probe-safety requirement:

Obligation and safe testability are separate axes. Operations with side effects (for example restart/update/control operations) must carry a probe policy such as passive/read-only, safe query, explicit opt-in, or prohibited automatic invocation.

Pilot:

Start with DeviceManagementService because it contains useful historical/version and optional-operation differences and directly covers the field-test failure mode. Only after the DMS pilot schema/gate is stable, sweep all supported service versions.

Completion gate before manufacturer-conformance automation:

- every operation in every supported service/version profile has a terminal obligation state;
- every `CONDITIONAL` entry has a machine-readable, source-backed condition;
- no unresolved obligation may generate a manufacturer fault;
- matrix and source locators regenerate deterministically.

## Phase D — implement structured Known-Issues runtime matchers

Only after Phase A and the locator hardening needed by diagnostics.

For each `reviewed` runtime mapping:

- replace free-text trigger descriptions with structured profile-specific match conditions;
- require exact service/version/authority context;
- add positive and negative executable evidence;
- preserve selected-XSD VALID/INVALID;
- never create undocumented aliases or automatic rewrites;
- link every runtime diagnostic back to its canonical finding and source locators.

Completion gate:

- no matcher is implemented from free-text matching;
- every matcher has dedicated positive/negative tests;
- deterministic manifest/generator validation remains green.

## Phase E — compose manufacturer-audit execution model

The eventual Prüf-SDK execution order must explicitly separate:

1. service/profile discovery and declared version resolution;
2. capability/operation-obligation resolution;
3. safe request planning;
4. transport/protocol result classification;
5. payload/XSD validation for applicable/supported operations;
6. semantic Known-Issues advisory matching;
7. final provider-facing explanation with exact source locators.

Hard rule:

A response such as 404 / OperationNotSupported must never become a manufacturer finding solely from the response itself. The exact service/version operation obligation must be resolved first.

## Mandatory product baseline — SDK-TOOL-001: provider-first successor to the legacy VDV301 tool

Explicit project-owner clarification, 2026-12-05. **Required future product capability; not implemented.** The product goal is not only an SDK or a collection of validation rules: a usable VDV301 field-test application must be built on the SDK, with a functional scope at least equivalent to the frozen legacy VDV301 tool, or improved. The SDK is the shared validation/execution authority; the application must use its public contracts rather than implement a parallel validator.

Required delivery sequence (does not reorder the active audit or existing Phase A–G work):

1. Complete the remaining audit, exact profile/operation knowledge and existing gates.
2. Implement and validate the primary SDK execution direction: **simulated/controlled client tests real service provider**. Complete the planned resolver, operation support/obligation, safe execution, protocol/payload validation and diagnostics as applicable.
3. Build the user-facing successor tool on that SDK and verify the provider-testing functionality against the actual legacy tool baseline. First independently inventory the frozen legacy tool's functionality and practical workflows from accessible source, executable, documentation and/or recorded field evidence. Make a traceable feature-parity and acceptance matrix, with legacy behavior, successor implementation, test evidence, improvements and explicit unresolved items. A claim of functional parity requires actual evidence, not merely a list of intended features. Do not copy legacy defects, obsolete assumptions, unsafe probes or incorrect version routing. Any genuinely incompatible legacy feature must be documented and explicitly resolved rather than silently dropped. UI framework, packaging, implementation language and exact feature list are deferred; this note does not assert that the legacy feature inventory has already been completed.
4. **Only after the primary SDK direction and the provider-testing successor tool have been implemented and successfully accepted** begin SDK-CLIENT-001 (simulated provider tests real client), including realistic mock data and multi-version scenarios. No parallel provider-simulator implementation now. This ordering is mandatory, not a choice between equal-priority initial features.

The later product acceptance gate must include the verified functional comparison, practical end-to-end workflows and regression evidence. Existing XML/XSD authority, source attribution, version boundaries, explicit authorization for live/device tests and manufacturer-protection rules remain unchanged. No implementation, new device tests, new simulator, dependency installation or XSD changes are authorized by recording this requirement. Do not interrupt the active DoorStateService audit.

## Deferred mandatory SDK requirement — SDK-CLIENT-001: client-side conformance and realistic service simulation

Recorded 2026-12-05 from the project owner's explicit field-use requirement. **Status: required capability, deferred; no implementation or device testing authorized now.** This is a later SDK/testkit development requirement, not a normative audit finding or a new item in the frozen 192-finding baseline. Keep the existing audit and provider-side SDK development order. Begin design/implementation only after the primary simulated-client SDK direction and the provider-testing successor tool under SDK-TOOL-001 have been implemented and successfully accepted, with a separate user-approved implementation step. Do not divert Phase C or pre-empt Phase D/E. Simulated providers are explicitly the second, later direction.

### Field motivation and scope

User-reported legacy VDV tool limitation: a procurement/project required PassengerCountingService V2.1; the PCS supplier implemented V2.1, but the onboard computer acting as subscribing client used V1.0. The legacy tool could not independently test this client behavior. This is a user-reported practice example, not independently reproduced traffic, a confirmed VDV defect, or a verified manufacturer nonconformance. PCS is illustrative; the requirement applies to every applicable supported service/profile and both interaction directions, including non-XSD/other protocol services where relevant.

The SDK/testkit must eventually support both modes: test a real provider with a controlled client, and test a real client/consumer with controlled simulated providers. Combined integration tests may be a later extension. Simulated providers must use exact independently audited service/version/dependency/authority profiles, discovery mechanisms, endpoint and operation contexts; no fabricated roots, aliases, latest-wins routing or candidate promotion. The simulator must be independently tested against the canonical validation rules before its responses can count as reliable evidence. For same service offered in parallel versions, distinguish advertisements and endpoint identity (port/path etc. according to the applicable convention), discovered/selected profiles, observed requests, subscriptions, immediate responses, callback delivery and any applicable heartbeat/termination behavior. Do not infer the actually used version solely from an XML payload compatible with several profiles, or from the advertised version alone. Preserve ambiguous evidence as unresolved.

### Proposed future test scenarios (not implemented)

- One required version offered, older-only offered, older and required versions offered in parallel; record exact client discovery, actual requested endpoint/operation and negotiated/used profile where observable.
- Service disappearance, reappearance and version availability changes; examine client selection, cache/TTL, reconnect/resubscribe, cancellation and fallback only against sourced requirements and configured project expectations.
- Relevant operations, valid immediate responses, changing data/callbacks, optional/conditional capabilities, defined unsupported/error behavior, and explicitly controlled negative scenarios; no unsupported code or callback ACK invented.
- Distinguish whether a message reached the client, whether it was acknowledged, and whether the client actually interpreted/used it correctly. Where client internal behavior is not observable, require an appropriate independent observation (client output, logs, display, downstream behavior, or authorized instrumentation) or mark not verified. Do not equate transport success with correct client processing.
- Expected project/procurement version and allowed fallback policy are independent configured acceptance criteria, not automatically VDV mandates. Separate protocol/XSD validity, source-backed client obligation, deployment requirement fulfillment, simulator/harness fault and unknown observation. No automatic newest-version preference and no manufacturer fault from an ambiguous/untested result.

### Realistic mock-data requirement and deferred architecture proposal

Provide reproducible service-specific, version-exact, semantically plausible scenario datasets rather than arbitrary schema-valid filler. A proposed approach is a reusable scenario/fixture engine with service-specific domain models and profile-specific serializers, sharing consistent vehicle/door/stop/journey/time identifiers and state transitions where appropriate. Example PCS scenarios: boarding/alighting at stops, multiple doors, counts changing over time, coherent totals when applicable and independently supported by the exact profile. Other service families need their own evidence-backed scenarios (door states, position, journey, ticketing, device status, etc.); non-XSD services use their exact protocol validation rather than synthetic XML. Provide deterministic replay, configurable timestamps/rates, event sequences and explicitly labeled invalid variants. Fixtures may later be derived from independently reviewed examples, documentation or authorized anonymized captures; no production passenger/vehicle personal data or raw captures required by this note. Keep the semantic scenario, profile encoding, transport/discovery simulation, observation and expected result separate. Validate every positive fixture against the exact selected authority and independently review realistic semantics; an XSD-valid sample alone is insufficient. Verify deliberate negative cases against a separate oracle to avoid circular self-validation.

### Future acceptance and safety boundaries

The deferred capability must be demonstrably able to distinguish the reported PCS selection case, including ambiguous/no-observation results, without attributing a test-harness or VDV artifact problem to a manufacturer. Cover applicable supported services/roles with documented scenario coverage; no blanket claim that all services have Subscribe or callbacks. Extend the existing live-integration backlog (LI-DISC/LI-SUB/LI-RES and protocol-specific tasks) only during the approved implementation phase, not as a substitute for the ongoing audit. Controlled isolated test network, explicit target/operator opt-in and side-effect policy required for any live simulation, discovery advertisement, callback or invocation; do not impersonate services on operational vehicle networks by default. Existing zero automatic-probe allowance and manufacturer-release block remain unchanged. No new code, simulator, fixture generation, CI/device jobs, external action or XSD changes are authorized by recording this requirement. Concrete architecture, data formats, scope of client obligations and test acceptance details remain for the later design review.

## Phase F — external remediation / VDV reporting / upstream PR triage

This is a separate later phase.

For every candidate:

- re-fetch the then-current official upstream state;
- search current open/closed PRs/issues for an existing fix;
- verify exact PDF/document source and visible locator;
- verify exact XSD blob/profile and component locator;
- review predecessor/successor history;
- record the strongest plausible disproof hypothesis and why it fails;
- run executable evidence when validation behaviour is affected;
- assess compatibility/code-generation/consumer impact;
- classify the proposed action: no action, SDK-only explanation, documentation report, GitHub issue, schema PR, authority clarification;
- prepare only the narrowest defensible correction;
- obtain explicit user approval before any external issue/PR is opened.

A finding is never automatically a remediation instruction.

### Open/unmerged PR remediation rule

If a confirmed finding affects content that is already under review in an **open, not-yet-merged upstream PR**, prefer correcting that PR's source branch directly instead of deferring the issue to the later consolidated VDV communication package.

Requirements before touching an open PR branch:

- the finding has passed the normal evidence and source-attribution gates;
- the affected PR actually owns the relevant file/change scope;
- the correction does not silently broaden the PR into unrelated work;
- the exact PR head branch and current upstream state are re-fetched immediately before editing;
- existing review comments and concurrent changes are checked;
- targeted schema compilation / executable evidence is rerun after the correction;
- the change is documented in the PR so reviewers can see what was corrected and why.

If the PR branch is not writable by us, do not manufacture an alternate history. Instead prepare the exact patch/evidence for the PR author or, if appropriate, a separate narrowly scoped PR after user approval.

Open-PR corrections are still subject to the XSD source-of-truth rule for all already released profiles. Updating an unmerged candidate PR changes only that candidate/integration line until VDV merges/releases it.

### External VDV communication package

When remediation triage is mature, prepare **one consolidated, human-readable VDV communication package** rather than sending unrelated ad-hoc messages.

The package should contain:

- a short cover letter explaining scope, audit method and the strict XSD-as-source-of-truth validation rule;
- an executive overview grouped by affected released version/service;
- a finding matrix with stable IDs and severity/impact described factually, not sensationally;
- a documentation-findings section;
- an executable-XSD-findings section;
- cross-artifact / semantic / authority-gap findings in their own section;
- a historical-correction section identifying findings that may justify a correction branch for an already released version;
- a next-version section for changes that may be inappropriate for a historical correction because of compatibility or semantic scope;
- exact PDF/XSD source locators and evidence for every externally reported item;
- explicit status per item: confirmed, likely, unresolved/not for external reporting;
- proposed handling per item: documentation clarification, correction-branch candidate, next-version candidate, GitHub issue, or no external action.

Correction-branch requests may be included in this same overall communication. If no suitable correction branch exists for an affected released version, the package may ask VDV whether such a branch should be created from the corresponding release tag.

Any actual GitHub pull request should nevertheless remain **small, technically isolated and reviewable**. The consolidated communication may reference multiple planned PRs, but unrelated fixes must not be bundled into one large code change.

Before sending the package, perform a final external-reporting review over every included finding and exclude any item whose attribution, version scope or evidence is not sufficiently closed.

## Phase G — release/freeze gate

Before calling the audit/SDK knowledge base complete:

- runtime mapping terminal;
- source locators complete;
- operation-capability matrix terminal for supported profiles;
- implemented matchers fully tested;
- diagnostics link back to canonical findings and immutable sources;
- manufacturer-report semantics distinguish capability, transport and payload failures;
- remediation candidates remain provenance-separated from runtime validation;
- CURRENT_STATE and handoff documentation contain exact counts, manifests and gate IDs.

## Immediate continuation order

1. Finish Phase A.
2. First micro-block: resolve `DRTIME10-002` from `not_designed` to a justified terminal runtime-mapping disposition.
3. Continue the 17 remaining candidates in small related service/version blocks, starting with the TicketingService candidates unless evidence indicates a safer grouping.
4. Run the Phase-A terminal consistency gate.
5. Begin Phase B source-locator completeness.
6. Begin Phase C with the DMS operation-obligation pilot.
7. Only then begin executable matcher implementation and later manufacturer-audit composition.
