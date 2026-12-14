# DRTRAINSET-001 — shared DNS-SD SRV example inconsistency

2026-12-14; PHASE-C-TSD-V22-TRANSFER-39. Parent 216f54fe003d57255aad46df3fe26146f327c82e, exact handoff49249128469 SUCCESS. Documentation-only registration pending full gate. No executable authority, XSD locator, runtime trigger or manufacturer verdict. Retain all historical192 records.

## Original-body backcheck and source authority

Reused actual byte-pinned render archives; no new local raw PDF download. Five TrainSet archive/run associations independently verified again through GitHub run artifact listings (all expected IDs, sizes and digests match actual local ZIP SHA256). Sixth GC comparison archive rehashed locally against prior digest. CRC clean for all six; 11 targeted original PNGs explicitly rechecked SHA256/size/dimensions/full decode, plus two additional TSD provider context pages extracted from CRC-checked archives. Ten TrainSet body pages (five per edition) and two GC table pages actually visually reopened at full displayed scale. The V2.2 p51 image was integrity-checked, not newly visually read; earlier full body/history review retained. No OCR. No new render needed.

| Edition | Actual body | Archive / run | PNG SHA256 | Role |
|---|---|---|---|---|
|2.1 p27|§§5.2–5.3 TSM trainset only and full bare-name SRV example|16718622907 / 49215472736|c1ffbb173281a1e3097d338cd02a6ed8c91d8e564cf89b6338b1ec0dfdf05d90|affected|
|2.1 p33|§6.3 TSD full bare-name SRV example|16705291962 / 49184374464|0b88f1beb39ea706737d1a765a756dc3e1a538eae9b2d5f2fd38c24d4b2e229c|affected|
|2.2 p28|§§5.2–5.3 TSM trainset only and full bare-name SRV example|16728817462 / 49240253004|fa63c6fa223da7e6ec5cef9a174d45a4ada569a124b81ffdb765897e2542440c|affected|
|2.2 p34|§6.3 TSD full bare-name SRV example|14922903550 / 45402521643|c36a63531665f7402b6e30a89d47dd68c953c75609570bcde426e0eaa2d182e8|affected|
|2.1 p39|§7 Service-to-Coach Assignment, mandatory ServiceName_CoachX_, suffixed TSM positive example|16705291962 / 49184374464|74c8efb518630fb070982fa99627d88bbabee5729cb19ffca8a5470fcd896687|comparison|
|2.2 p41|§7 same required rule and positive example|16720778011 / 49222151330|2fb137a1c4f56ba4fe6a0c4e272d96a88198216f8c4f1cd2219862f8cb192f65|comparison|
|2.1 p23|§§4.2–4.3 TSI coach IP network, bare SRV example|16705291962 / 49184374464|3036440479413fdc09345c022098a577e336510a4fe38db8dc325aaad87173d6|negative control|
|2.2 p23|§§4.2–4.3 same TSI network|16728817462 / 49240253004|9739e3a27061e7477f009fcee441f5bc0530aa8c3a14e266e40b2504138972e5|negative control|
|2.1 p32|§6.2 explicit TSD trainset IP network|16718622907 / 49215472736|manifest retained|comparison|
|2.2 p33|§6.2 explicit TSD trainset IP network|16720778011 / 49222151330|manifest retained|comparison|

Exact pins TRAINSET_V2.1 8eb53f2e960d125382e22d9c58dff8685c041001cf39a87ed4d12bb266bbe12e /1708401 bytes,51 pages; TRAINSET_V2.2 c1946694a1809933a9a4a23adff1c551effdb0a2fbc6a7f7f68faec0b0c7bd6e /1744296 bytes,54 pages. All original manifest page sets verified as containing the cited loci. Technical sections shared EN body; no duplicate German technical locus. Actual affected examples and MUST wording not struck out. Prior full source and reference review remains valid.

## Disproof, scope and identity

The examples could illustrate only the general SRV format or bare service identity before the additional section 7 rule. The bare identity token alone is not erroneous; however both are complete labeled SRV examples for services expressly provided in the trainset IP network. Section 7 expressly requires the additional Coach marker and trailing underscore and even provides a suffixed TSM positive example. No exemption or replacement by TXT coachnumber is stated in reviewed sources. TSI is the coach-IP-network negative control. Finding limited to inconsistent documentation examples, not provider nonconformance or an inferred parser rejection.
The optional manufacturer/device suffix is a recommendation, unlike mandatory coach marker and trailing underscore. V2.2 GC EN p33 Table3 explicitly requires TXT coachnumber in trainset network and deviceclass/deviceID from 2.2; DE p27 Table3 lacks all three. Both actual original pages reread from artifact16107942303 SHA256 a5c02e99993001e8c93e28d29fdae528c159d379528eab7e312861f7a777f15a, exact GC pin96cf4a146e0c7bfc12eb21a5701d73ed3c570d7689c9f738450cc783206af051. TXT is a separate field, not evidence that the §7 SRV name requirement was withdrawn. Existing DISC-003 remains unchanged. Do not infer whether a mixed implementation must publish both fields in a specific project or that a parser rejects bare names. No network calls.
Reopened historical 192 semantic/source-locator/body/version-boundary and immutable provenance baseline, existing correction overlay, 77 runtime mappings, 12 selected-XSD and 3 documentation-only supplemental entries; no matching semantic/locus identity. DISC-003 concerns missing German TXT attribute rows, not SRV names; DR3012-002/DR3012V20-002 SRV Weight and DR3012GC22-002 heading issue are separate. Existing TrainSet IDs address different loci. One cross-service ID for four examples.
The actual frozen inventory nested entries were searched, not only its top-level keys; exact correction overlay reviewed. The ID is new and globally distinct. No per-edition or per-service duplicate. Both registered editions affected, actual adjacent publications independently inspected; prior TSD-001 verified catalogue/release boundary reused with explicit limitation: no fresh exhaustive catalogue search. V2.3 release tag not a third dedicated PDF. No claim of an official correction. The v0.2 documentation lane uses a Python structural validator, not a separate JSON schema; prior 404 was a nonexistent file path, not missing actual register/validation access. Existing validator and v0.2 policy read unchanged. No weakened checks.

## Registration and gate

Append one entry DRTRAINSET-001 to v0.2; counts staged 4 document records, combined16 (10 executable-confirmed,6 context incl4 doc,0 implemented), frozen192 unchanged. No XSD or runtime or SDK ingestion. Six TSD V2.2 operations remain reviewed unresolved, no profile credit: accepted27/39,421/378/163/258; ordinary96 and special2,0 probes. Full schema-audit and handoff required before acceptance; actual archive/log checks required. Preserve TSD-005/006 and prior gate evidence. After accepted registration, prepare exact standalone TSD V2.2 module and separate parametrized model; no ordinary Get closure expansion. No AI-Memory write until gated milestone.
