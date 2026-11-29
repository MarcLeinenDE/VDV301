# VDS-001 source-locator and version-boundary review

Status: **gate_pending — visual evidence requested, not complete** (2026-11-29).

Starting terminal HEAD: `7366d50ef22632103992939e0f3c06bbaa8cb6dc`, 168/192 complete. TVS-003 substantial and final schema/handoff gates independently rechecked SUCCESS; ai-mem PR 425 merged.

## Preliminary independent authority check

- Official upstream annotated tag VDV-301-1.0 object `ef38d3babebfbb72e6bcdc42c7026e13bab77f69` resolves to commit `f5b53785f703e898632603eec3bfa3555a79fdba`. Recursive tree 13 entries, not truncated, no VideoDisplayService XSD. Aggregate `IBIS_IP_V1.0.xsd` blob `41289eaed2674a169fdf77a10a2eff293c76d5c4` read in full, no VideoDisplay token, eleven includes (Common/Enums and nine service XSDs). Exact filename history query `IBIS-IP_VideoDisplayService_V1.0.xsd` on upstream default history returned zero commits; this is a bounded search, not proof no external copy ever existed.
- VDV-301-2.0 tag resolves to `f2569a91f0a7c737a0ca7c0280b28ad223d7ee08`, complete recursive tree 20 entries. VDS blob `fcfdadd3b62a584370cae326004050b4dc832e23`, Common `8608e3dcd665c197c34da7f6ec6af5a3758da164`, Enums `27e3c183b00381d959622d13c10543123af8eef6`. Branch VDS tree blob matches. Full dependency content/strict profile check still pending.
- VDV public catalog lists the 05/2017 V1.0 publication. Public PDF text for V2.0 foreword (p4) explicitly states compatibility with VDV301 1.0 and 2.x; this is not evidence that V2.0 is an exact V1.0 XSD. Visible pinned page review remains pending.
- Existing runtime mapping: V1.0 unresolved only, unsupported_profile, strict_profile_resolution_failed, reviewed_not_implemented. Do not silently substitute V2.0. No new classification or runtime implementation yet.

## Visual fallback

Live screenshot attempts V1.0 p4/37 and V2.0 p4/11 returned cache miss. Local direct source retrieval failed DNS. Historical visual run artifact listings 33225843645 and 33226294383 returned empty. Existing pinned renderer requested for VDS_V1.0 p1,4,8,37-39,44; verify source SHA256/size and all PNG hashes before visual reading. Then request V2.0 p1,4,11-12 with its exact pin. No body or version-boundary credit yet.

Semantic and source-locator aggregate files exceed contents endpoint inline response limit; use exact blob/ranged access or canonical tooling before modification. No registry or XSD changes in this request.
