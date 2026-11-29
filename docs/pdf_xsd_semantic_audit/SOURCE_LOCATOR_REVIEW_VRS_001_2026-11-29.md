# VRS-001 source-locator and version-boundary review

Status: **gate_pending — original body and authority boundary verified; full gate pending** (2026-11-29).

Starting terminal HEAD 5a1f478497302d58efb021fe912fd3378511827b, 181/192. Final VLS-005 schema 46290989311 and handoff 46290989321 SUCCESS, ai-mem PR #491 merged and facts read back. Canonical semantic entry authority_gap/confirmed, V1.0 unresolved only, runtime mapping reviewed_not_implemented. VRS-002 remains separate.

## Exact pinned original evidence

Public catalog retrieved 2026-11-29 (cached retrieval possible), only V1.0, V2.0 and V2.4 VRS publications listed. Interactive PDF screenshots returned cache miss; historic pin/render runs have no downloadable artifacts. Existing deterministic fallback requested three source-specific render runs with same-commit gate_pending state. All three render and all three intermediate handoff gates succeeded. Three ZIP SHA256 values independently matched GitHub digests; ZIP integrity clean; all 13 PNG sizes, dimensions and hashes matched their manifests. Each source pin and byte size matched the canonical registry.

| Source | Render run | Artifact | ZIP SHA256 | Source size |
| --- | --- | --- | --- | --- |
| V1.0 | 46292324238 | 15322682247 | ed866497d74749599994f05fd3398bbbe03402ca51664dc38d1c660746abb09a | 1227302 |
| V2.0 | 46292338388 | 15321988080 | 52da4e99f48f6b6f3fa1250d7223868f2d57528edab1ea9241b34a615bf28b8b | 941841 |
| V2.4 | 46292351244 | 15322508013 | 04c6bcc992886ee0ad666948f6b2993ad0b516a6c449c4b5215c98ead3bb2960 | 1036423 |

| Source | Printed page | PNG SHA256 |
| --- | --- | --- |
| V1.0 | 1 | c51e31b9b48c3837c657fcfd21fd72d039a07e871539f5c0057478710b68e644 |
| V1.0 | 4 | 0553733e6a37ae53007ceb404ee63f59dec9dea4b88355a57c65d244a2ea92d0 |
| V1.0 | 8 | b3ee62678566b818f9b5a444d2976188ffa881bdf7315348d34d1c73e39d8dbf |
| V1.0 | 42 | e9530d5ee521afe067a38732119894003d264fa905742f5dfa0f07c958bc2ce7 |
| V1.0 | 50 | dc608c98b9884d02ba18b83b0e1ce415f4ff1e9b14b000e599e87ace96ffa958 |
| V2.0 | 1 | df6a261779cccd97764946e5f171387b7dce7fef2b969460c3f36202f916c553 |
| V2.0 | 4 | 695a516604c76ca797d8c423bca99eefe14e7889005294a2ad308b2cf6a549e6 |
| V2.0 | 17 | 94250748e1f854f072ed147cfd9efe47792ef724d44b00324dfc801d6693c1c2 |
| V2.0 | 24 | b39a091751c907ff63177599c8167060c9c4cd1d3b2d469d6d51388ffcc9eaa3 |
| V2.4 | 1 | a0066fea0391d019a3c1aa0b979b8a3b0eae859ce5f618c5497f95e6c0d12388 |
| V2.4 | 6 | 332ffacc014121014d68cb4e2ac209aa82bfa14b0f1086a52eb6b9a0aa892a98 |
| V2.4 | 19 | 323faefbb7c2da312c7da198ab2abadebd747bc301752a8229a7a4b197fed077 |
| V2.4 | 27 | 1d4ceb1bc6753bf86463e2e674caec88972e33be84f709549cb1e02c9ef7d098 |

V1.0: p1 title/date, no independent service version number on cover; catalog explicitly V1.0. p4 both forewords correct 301-2-12. p8 §1.1 bilingual extension proposal for VDV301 V1.0 and §1.2 German video component defined but unspecified. p42 visible Table 5: eight named operations, five no-payload control/state requests, one PauseRecordingRRM request, generic Subscribe/Unsubscribe; common VideoRecordingStateResponseStructure for six controls/state. p50 §5 empty history. V2.0 p1 explicitly V2.0; p4 both languages base compatibility 1.0 and 2.x; p17 visible Table 1 identical operation family. p24 §3.3 Table 6 viewed as additional test context only, not authority evidence or live test. V2.4 p1 explicit V2.4, p6 bilingual same compatibility, p19 Table 1 eight operations, p27 §4.1.1 no functional upgrade, §4.1.2 two technical corrections. Shared English technical tables, not independent translated service editions. Other finding observations not credited.

## Exact release routes and active disproof

Annotated tag VDV-301-1.0 ef38d3babebfbb72e6bcdc42c7026e13bab77f69 resolves to f5b53785f703e898632603eec3bfa3555a79fdba. Recursive tree complete (13 files, 12 XSDs). All 12 XSD contents fetched with returned blob SHA matching the tree; no case-insensitive VideoRecording, Video.Recording, StartRecording, StopRecording, PauseRecording or RecordingState token. Aggregate IBIS_IP_V1.0.xsd blob 41289eaed2674a169fdf77a10a2eff293c76d5c4 contains 11 includes (Common, Enums and nine service XSDs), none VRS. Expected exact filename default-branch history query returned zero commits. Bounded result, not claim no unpublished/third-party schema exists.

VDV-301-2.0 resolves to f2569a91f0a7c737a0ca7c0280b28ad223d7ee08. Exact branch/upstream contents and blob identities matched for service 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7, Common 8608e3dcd665c197c34da7f6ec6af5a3758da164, Enums 27e3c183b00381d959622d13c10543123af8eef6. Service directly includes both, Common includes Enums, Enums none. V2.4 PR #27 independently confirmed open/unmerged head 0aa728aab47a7f13b6f36da415581d51592c4ca7; exact service blob 07ff2c41731e63fd85b203e4b8e0186136caaaaf equals working branch; includes V2.0 Common/Enums. This is separate candidate context, not closure of VRS-002, not official release or V1.0 substitution.

Strongest counterhypothesis: later compatibility with base VDV301 1.0 could justify using later service XSD, or aggregate V1.0 may contain hidden service declarations. Exact release closure and explicit distinct service versions disprove both for the checked strict route. The historical EV-166 ZIP 10346331279 independently matches SHA256 da205bc769db11a5406a11de1c2febeb6c38745924d51835fe7a22b6fd978309; JSON authority boundary confirms no substitution and candidate-only V2.4. Routing manifest contains exact V1.0 unresolved entry, V2.4 candidate explicit opt-in, no V1.0 alias/substitute. Runtime mapping remains reviewed_not_implemented, V1.0 only, strict_profile_resolution_failed -> unsupported_profile. Exact V2.0 official successor and V2.4 candidate kept separate. Added 16 test-only manifest assertions covering unresolved V1.0, no substitutes, candidate status and mapping scope. No XSD mutation, new XML instance test, production resolver or runtime implementation, or semantic/runtime mapping change.

## Scope

V1.0 first and last affected for VRS-001; V2.0 first available nonaffected successor with official strict family. V2.4 later candidate context; its official-release gap remains VRS-002. No earlier/intermediate/later dedicated VRS publication established in retrieved catalog. 182/192 recorded, full gate pending. Next VRS-002 only after terminal closure and Memory PR.

## Final-gate infrastructure correction

Final schema run 46292947464 attempts 1 and 2 failed before any audit check, at lxml 6.2.1 sdist build due missing libxml2/libxslt development packages; no artifacts. Substantive run 46292782644 succeeded with lxml 6.2.0 cp312 manylinux wheel and jsonschema 4.26.0. Pin existing lxml dependency to previously tested 6.2.0 and require binary wheel for lxml only; no new software package, no XSD or validation logic change. Reopen VRS-001 gate_pending for a full rerun; historical substantive PASS is preserved. No new finding or scope credit.
