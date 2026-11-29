# VLS-003 source-locator and version-boundary review

Status: **gate_pending — original body and language/version boundary verified; full gate pending** (2026-11-29).

Starting terminal HEAD 2b11e62b2820a5197f578c1a6e6eb11f70869b17; 178/192 complete. Final VLS-002 schema 46275516950 and handoff 46275516866 independently verified SUCCESS at that HEAD; ai-mem PR #477 merged. Canonical semantic entry VLS-003 has V1.0 documentation only, confirmed_pdf_defect/confirmed, warning, runtime_match not_applicable; no runtime mapping entry. Exact semantic scope retained.

## Reused pinned evidence, independently rechecked

- VLS_V1.0 render run 46273027981 artifact 15314776920, ZIP SHA256 a19c6f3228446a6ec7716b93963c9aa8786caf1ef56eec99a55a27995e8509ae. Source pin f535673427ff8f495102e1fc7723ca157408949b981572c4342b862f6d9c2a3c / 1166329 bytes matched current registry. All six PNG SHA256/size/dimensions matched.
- VLS_V2.0 render run 46273220276 artifact 15315575244, ZIP SHA256 5eb060682eaf00c9932eada65b6177c48d05a323b7679407b5c965495127c083. Source pin d75a543c138f21c4ad370925ca7f306bcde7d692ce793ddc1d51bdcf6032787b / 1218788 bytes matched current registry. All eight PNG SHA256/size/dimensions matched.
- ZIPs were already locally available from VLS-001; independently rehashed both and all 14 PNGs, not merely trusting report. Four original pages reread visually, p1/p4 in each edition. No new retrieval or render required.

## Actual visible body and independent controls

V1.0 p1 cover identifies VDV-Schrift 301-2-11, 05/2017, VideoLiveService; catalog (VLS-001, checked 2026-11-29; cache possible) establishes V1.0 label. p4 Vorwort final German paragraph: erroneous part number 301-2-1. Immediately adjacent Foreword final English paragraph: correct 301-2-11. Footer independently confirms 301-2-11. Earlier general references to VDV-301-2 are correct and not this defect.

V2.0 p1 explicit V2.0 and 08/2019, same part number 301-2-11. p4 Vorwort and Foreword now both name 301-2-11, general video-service family 301-2-11/12/13 and specific VLS 301-2-11, compatibility with base VDV301 1.0 and 2.x. Footer also correct. The English V1.0 lane was already correct; correction is German only. No earlier/intermediate/later dedicated VLS publication in catalog checked for VLS-001. This is a bounded targeted foreword review, not exhaustive whole-document visual pass.

## Consequence

VLS-003 confirmed_pdf_defect/confirmed, documentation-only warning. German V1.0 p4 Vorwort final paragraph incorrectly identifies 301-2-1; adjacent English Foreword already correctly identifies 301-2-11, as do p4 footer and p1 cover. V2.0 p4 both forewords correctly identify 301-2-11 including service-specific identity; no correction needed in V1.0 English lane. Only German V1.0 foreword affected, V2.0 nonaffected correction boundary. Base-version compatibility is not service-XSD authority. No alias, XSD change, runtime trigger or new XML instance test. Do not use erroneous number for document/profile resolution. No invented alias or inferred protocol requirement. VLS-001 historical strict profile unresolved remains independent. No change to canonical semantic/runtime mapping or XSD, no new XML tests. Source locator/body/boundary 179/192 recorded, gate pending.
