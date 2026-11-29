# VRS-007 — withdrawn choice-notation archival review (2026-11-29)

## Decision
VRS-007 withdrawn/non_defect/confirmed, contextual_only, no_runtime_diagnostic, runtime_match not_applicable. Visible VRS V1.0 p43 Table 6, V2.0 p18 Table 2, V2.4 pp20–21 Tables 2/3 correctly use a/b XML-choice notation, not a negative minimum. Independent V1.0 DE and EN base definitions and bilingual V2.0–2.4 base conventions confirm rule. V1.0 strict VRS XSD unresolved; exact V2.0 official four-way compositor disagreement remains VRS-003 only; V2.4 nested candidate control not official. Historical persistence/movement claims superseded, no new defect, acceptance claim, runtime mapping or XSD changes.

## Original visible evidence
- VRS V1.0 p43 §3.5.1.2 Table 6 and V2.0 p18 §2.5.1.2 Table 2: a State -1:1; ordinary AlarmArchiveFillLevel and OperationErrorMessage 1:1; b StartStopMode -1:1.
- VRS V2.4 p20 §2.5.1.2 Table 2: a VideoRecordingState / b OperationErrorMessage share -1:1. Table 3 pp20–21: nested State 1:1, fill and mode 0:1. Table role-description issue is VRS-011, not this finding.
- VDV 301-2 V1.0 DE pp51–52 Table 5 and §6.1.3.3 p52; independently rendered EN pp50–51 Table 6 and §8.1.3.3 p51. Both define the minus as a choice marker; a/b labels and optional choice -0:1. V2.0 bilingual pp84–86 Tables 9/10 and §6.1.3.3; V2.1 p87, V2.2 DE p64 EN p68, V2.3 DE p64 EN p68, V2.4 DE p68 EN p72 confirm unchanged convention. Grouping column serves documentation, not independent XML compositor authority.

## Provenance and disproof
| Artifact | SHA256 |
| --- | --- |
| 15327658939 | 34952109a025b9d2c882b4f41f553f3ace8dd90bd71d9742107e7c894212a381 |
| 15328580056 | 40a3b1a9ca33f60f8bbb65571351eca1841f5782c5d2faef1378005db1674bcd |
| 15328290662 | 1d0f9af49d80c4a36ae1f285e44cf9178e8f55431ea52f48e811a2f748ff9242 |
| 9892036202 | 263b468f0d5752fa160e7d03e5097482c49e3e56650c8b33d014cc0cf5297030 |
| 15332240280 | d358d3df32bda666ded0f75aae91ea7be3f3283ca9db79f328716e5ebf16ea7c |

All five ZIPs intact; eight reused VRS and two new EN PNGs checked against manifest hashes, sizes and dimensions; six raw base PDF hashes and sizes verified against canonical pins before twelve local page renders. New EN V1.0 source SHA256 e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 / 2403598 bytes; p50 PNG 8e99db642e2c479633a5142a6fdf6cfa5ebadf05a8b6b2a9cf7fc792898d3d3e; p51 PNG 9eec88b923121e9f70469eafdd62ac0b178df37a1226c1beb1e3a0f135bfdc44. Live screenshot cache miss and local DNS failure; reused verified archives and requested new EN original render (46315909910 SUCCESS, handoff 46315909964 SUCCESS). No new catalog retrieval; VRS-001/002 publication scope reused.

Exact official V2.0 service blob 6ef0dae64ce6f4d3aa4f652d6d166896e71aaac7 and candidate V2.4 07ff2c41731e63fd85b203e4b8e0186136caaaaf match respective upstream refs and work branch; Common 8608e3dcd665c197c34da7f6ec6af5a3758da164 and Enumerations 27e3c183b00381d959622d13c10543123af8eef6 exact V2.0 shared dependencies. V2.0 single four-way choice (40–46) does not match PDF ordinary peers + choice. V2.4 candidate outer choice (39–43) and nested sequence (61–65) match later control. Existing EV-103 VRS-003 tests disprove conflation: State alone valid, State+ordinary peers invalid official V2.0; State+StartStopMode alone is not proof of PDF/XSD disagreement. Prior final artifact 15330724836 SHA256 12cc2afdab00b8c24df71617e285c4c0e39235cd3e5a9d1480ebe381aeb58325 intact; 25/25 status and CSV exit zero, 485 EV-103 OK lines. No new instance tests needed for withdrawn notation-only claim. No new XSD or runtime mapping.

## Historical and boundary disposition
No affected publication or corrected successor for the false premise. Preserve historical register and correction overlay; never reactivate VRS-007, never interpret -1:1 as negative minOccurs. VRS-003 is independent, selected XSD normative. The 188th completed register locator counts archival coverage, not a newly confirmed error. Full gate pending.

Evidence: docs/pdf_xsd_semantic_audit/FINDING_REVALIDATION_VRS_2026-09-14.md; docs/pdf_xsd_semantic_audit/AUDIT_CORRECTION_DELTA_CHOICE_NOTATION_2026-08-29.md; audit_registry/deep_read_findings_correction_choice_notation_2026-08-29.json; docs/pdf_xsd_semantic_audit/SOURCE_LOCATOR_REVIEW_VRS_003_2026-11-29.md; VRS V1.0 render 46306065345 artifact 15327658939; V2.0 46306080777 artifact 15328580056; V2.4 46306096789 artifact 15328290662; Base raw PDF archive 33752224704 artifact 9892036202; EN V1.0 pinned render 46315909910 artifact 15332240280; Prior full result artifact 15330724836 EV-103 VRS-003 matrix; exact official VDV-301-2.0 and PR #27 candidate head 0aa728aab47a7f13b6f36da415581d51592c4ca7.
