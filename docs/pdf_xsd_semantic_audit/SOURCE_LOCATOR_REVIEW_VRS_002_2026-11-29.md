# VRS-002 source-locator and version-boundary review

Status: **gate_pending — original body and authority boundary verified; full gate pending** (2026-11-29).

Starting terminal HEAD 6e7ee6910a1ddd70e5f49ea60b9fe6111c6969b6, 182/192. VRS-001 final schema 46293280752 and handoff 46293280774 SUCCESS; ai-mem PR #494 merged. Canonical finding authority_gap/confirmed; official V2.4 unresolved and exact candidate separately scoped. No change to canonical semantic or runtime mapping.

## Exact pinned publication evidence

Official catalog retrieved 2026-11-29 (cached retrieval possible), dedicated VRS versions 1.0, 2.0, 2.4 only. Public V2.4 PDF native text returned; four live screenshots cache miss. Reuse exact archived original renders from VRS-001. ZIP integrity, SHA256, manifest source identity/size and all eight PNG hashes/sizes/dimensions independently rechecked. Seven material original pages visually reread.

| Source | Run / artifact | ZIP SHA256 | Source SHA256 / bytes |
|---|---|---|---|
| V2.0 | 46292338388 / 15321988080 | 52da4e99f48f6b6f3fa1250d7223868f2d57528edab1ea9241b34a615bf28b8b | fbe9e68e72de4e5450f562aa6a6117283a94f87a28bded0e05458670527b6c5f / 941841 |
| V2.4 | 46292351244 / 15322508013 | 04c6bcc992886ee0ad666948f6b2993ad0b516a6c449c4b5215c98ead3bb2960 | d1a3cf36b4a9719ff8d233a84ade34ed7ff9c3dccb58f8a8688727d82a568a7b / 1036423 |

V2.0 p1 cover 08/2019, p4 DE/EN foreword, p17 actual Table 1 operations. V2.4 p1 cover 01/2023, p6 bilingual foreword, p19 actual Table 1 operations, p27 §4.1.1/4.1.2 version history (no functional upgrade; subscription copy/paste corrections and GetVideoRecordingState clarification). The history is not a release-XSD attestation. Eight PNG hashes as recorded in VRS-001 reproduced exactly; V2.0 p24 hash checked only. No new claim on VRS-003/004/005; those retain separate review.

## Upstream release disproof

GitHub release list returned VDV-301-1.0 through 2.3 (five releases). Expected ref VDV-301-2.4 returned 404; generic tag list endpoint not available. All five release trees were fetched recursively, none truncated:

| Release | Commit | VRS service file |
|---|---|---|
| 1.0 | f5b53785f703e898632603eec3bfa3555a79fdba | absent (VRS-001) |
| 2.0 | f2569a91f0a7c737a0ca7c0280b28ad223d7ee08 | V2.0 |
| 2.1 | 585e0bea34b64887db4276f1c94d5f3e78f06c66 | V2.0 |
| 2.2 | f283697124750d12189b960b302b399769bad530 | V2.0 |
| 2.3 | 39bf0c5bd7722eb1fae1069c8ad0bf37f487e9ef | V2.0 |

All four V2.0–2.3 service tree entries share 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7. Default master base 14880bb33beec5c5dffe96315b730bd6c094a585 complete tree only VRS V2.0. No official V2.4 service authority in these checked routes; bounded finding, not claim no other unpublished or unobserved source exists.

PR #27 metadata freshly checked: created 2023-01-05, open, merged=false, closed_at=null, merged_at=null, head 0aa728aab47a7f13b6f36da415581d51592c4ca7 (dirkweisser/VDV301 master), base above. Mergeable and a synthetic merge_commit_sha do not attest a merge. Diff contains new AnalogRadioService V2.4, VRS V2.4, Common V2.4 and Enumerations V2.4. PR-head tree complete; despite those additional V2.4 dependencies, VRS service explicitly includes the exact V2.0 versions. All three PR-head file contents and Git blob identities match work branch:

| File | Git blob | Authority |
|---|---|---|
| IBIS-IP_VideoRecordingService_V2.4.xsd | 07ff2c41731e63fd85b203e4b8e0186136caaaaf | candidate |
| IBIS-IP_common_V2.0.xsd | 8608e3dcd665c197c34da7f6ec6af5a3758da164 | official release |
| IBIS-IP_Enumerations_V2.0.xsd | 27e3c183b00381d959622d13c10543123af8eef6 | official release |

Common includes Enumerations V2.0; Enums no includes. Later official dependencies do not promote candidate root; latest-dependency-wins forbidden. Counterhypotheses (official publication implies official schema, mergeable implies merged, same version number implies same-version dependencies) disproved for checked evidence.

## Executable scope and test guards

EV-166 archive 10346331279 rehashed da205bc769db11a5406a11de1c2febeb6c38745924d51835fe7a22b6fd978309, ZIP clean; authority JSON confirms candidate-only V2.4. Last terminal result archive 15322727432 rehashed 8e1196dfcc4e9a5e49f1745f33cd919e7435e9240e256e45f53e595299b6705e, ZIP clean; generated profile inventory contains exactly VRS official 2.0 and candidate 2.4, V1.0 unresolved, exact V2.0 dependency closure. EV-103 log confirms V2.4 candidate compiles and accepts grouped-state control; historical candidate test does not change V2.0 or establish official authority.

Existing policy allows explicitly selected candidate profile as valid validation authority for that profile, with transparent provenance. No implicit fallback, no official strict profile for V2.4. Mapping unsupported_profile activates only on strict_profile_resolution_failed; reviewed_not_implemented. Added 14 manifest regression assertions guarding PR provenance, root classification, no invented routes, exact dependency graph and mapping scope. No production resolver, new XML-instance case, XSD change or semantic/runtime mapping change. VRS-001 and VRS-003 separate. 183/192 recorded, full gate pending.
