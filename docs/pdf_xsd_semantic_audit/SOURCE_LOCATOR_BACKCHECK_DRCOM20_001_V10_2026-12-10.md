# DRCOM20-001 — historical V1.0 lower-boundary backcheck (2026-12-10)

Parent ff20ddc1b9293883ad4c43d1a98648da4e16651b, Phase C JIS V1.0 transfer paused for mandatory existing-finding scope correction. One existing finding; no duplicate identity. Earlier source-locator report 2026-11-12 and frozen historical reports remain intact. This correction supersedes only the inference that no comparable V1.0 source exists and the resulting exclusion from affected scope.

## Verified original body evidence

VDV301-2_V1.0_EN Jan2014 p113 §11.17 T202 visible wrapper types; PDF SHA256 e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 2403598 bytes, PNG27518e452803f7a03ea966b14ecfa55d00221958a22aef266a032d1d025d4df0, run48472026868 artifact16366821088 ZIP915dd238d7f872ef2c7a28e3d3a9647e82681417b1ba7bff122d82a3138b536d.

VDV301-2_V1.0_DE July2016 p73 §8.17 T52 visible wrapper types; PDF SHA256 2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75 1790447 bytes, PNG365e7dd03ac48d44249d2b940e6dd5723d4f2e9c795a8d18b171d9b633d892da, run48473257658 artifact16365799061 ZIPc370e37070fa8c49fefc4be687493af66411a7cde51e20aaa82c116f841759b2.

The separate 05/2017 COMMON_V1.0 36-page publication lacks its own InternationalTextType member table (p7 reference and p11 unrelated Table17); this document-specific observation remains true, but does not exclude historical V1.0 because the independently verified 01/2014 EN and 07/2016 DE aggregate publications both explicitly define the conflicting wrappers. No exact released V1.1 schema inferred.

Both tables name mandatory Value and Language as IBIS-IP.string and IBIS-IP.language. Exact official Common V1.0 instead uses required direct xs:string and xs:language at lines708/709; separate wrappers lines831/807 contain required nested Value and optional ErrorCode. Earlier V2.0–V2.4 body evidence retained. Strongest disproof of editorial abbreviation or harmless alias: original notation omits only Structure/Type suffixes, both wrapper names resolve to different existing complex types, and the actual instance shape differs.

## Exact executable evidence

Exact V1.0 Common 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c and Enumerations a9bea5bc73003ed91ded8519db06c32c4067831d (official VDV-301-1.0 and VDV-301-2.0 tags and branch identical); schema-audit-validation run48478407443 job148919570552 exact ff20ddc1b9293883ad4c43d1a98648da4e16651b PASS 9/9, five VALID and four INVALID; all negatives SCHEMAV_CVC_TYPE_3_1_2 including independent Value/Language and BeaconPoint.Desciption context. Handoff48478407436 SUCCESS. Synthetic type-test roots only.

Five VALID: direct primitives, direct primitives with optional ErrorCode, standalone actual string wrapper, standalone actual language wrapper, BeaconPoint context with direct primitives. Four INVALID: isolated nested Value, isolated nested Language, both nested, and nested in actual BeaconPoint.Desciption context. All four include decisive simple-type child-content error. Focused runner log inspected, not just status. Earlier EV118 and later historical executable evidence retained. No fresh V2.x matrix claimed. Exact-authority test remains in audit CI.

## Disposition

Same DRCOM20-001, six affected selected Common XSD lanes (V1.0, V2.0, V2.1, V2.2, V2.3 official; V2.4 candidate/integration only). Seven comparable original tables (two historical aggregate plus five Common). Separate 2017 Common omission is not correction evidence. No released V1.1 schema inferred; CE-020 independent. Existing confirmed assessment and reviewed invalid-only advisory class unchanged; no implementation, aliases, conversion, XSD mutation, new root claims or new IDs. Synchronized semantic registry, source locator, PDF body verification, scope boundary registry and runtime mapping including DE/EN diagnostic wording and exact affected profile list. Prior historical review block is immutable evidence, not current scope authority. Counts 192/192 historical findings/boundaries, runtime77/115/0, inventory18/39,350/307/163/187,83 groups,17 exclusions,5+2 unpaired Gets,0 probes unchanged. Other Common observations (TimetableDelay, unsignedInt) and JIS candidates A–E remain separately open.

Gate pending: verify exact new HEAD full schema-audit and handoff, then required terminal clean handoff for this existing-finding correction; only after terminal evidence proceed with JIS and knowledge review. No ai-mem update yet, no live operations.
