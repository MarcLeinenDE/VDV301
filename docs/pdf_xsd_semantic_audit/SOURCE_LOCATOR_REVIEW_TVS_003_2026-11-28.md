# Source locator review — TVS-003 (in progress)

Date: 2026-11-28. Parent 0187b9cddb4eb845137d951e0346aa2574907661. TVS-002 final gates 46198742613 / 46198742591 SUCCESS, ai-mem PR 420 merged. Canonical progress 167/192, first missing TVS-003.

## Scope and review plan
Frozen finding TVS-003, semantic registry 4e9548edfaca7c793d744ea39fa4f9851f954ee9, confirmed_pdf_defect/error_with_advisory. Historical V2.2–V2.4 scope; V2.1 nonaffected predecessor with original CurrentStopPoint concept. Separate DRTVS21-003 truncated flow name and DRTVS21-001 NMToken case mismatch must not be conflated. Prior TVS-001 verified source pins and official/candidate boundaries; reuse exact page 10/12 and 18 archives from that block after independent hash checks. Need fresh page 14 tables for all four editions, compare actual captions and data rows, V2.3 correction claim, exact global root/data/type declarations and full payload controls. No alias or runtime implementation. No locator credit yet.

Requested TVS_V2.1 p14, pin 676c05d7615f2f2ce95ec4eb085428cb0c970a4226809566e8968200df69988d (752652 bytes), parent 0187b9cddb4eb845137d951e0346aa2574907661. Pending visual verification.

Requested TVS_V2.2 p14, pin 1915a1b12c24386e9a8ab5638fd88af6a442b5e42586b7b2d48f03e9a4205083 (785931 bytes), parent 98e719534827505bca85a555461471c42ddf6bab. Pending visual verification.

Requested TVS_V2.3 p14, pin 74d9fd279e13f2661be24319c414ef9128b61c8fc6f30ea62b63f92f94ddbff4 (404383 bytes), parent 9645dbca4b5bf5d2f8e7702994361cd84f244180. Pending visual verification.

Requested TVS_V2.4 p14, pin e7caca3de444b3eca15d539572cd4b896e56e5bb608b4827211b51be0ad56c51 (864860 bytes), parent d7c3265475be58a3d5531013293dfa43d4057041. Pending visual verification.

## Visible original body verification
Four new p14 render jobs SUCCESS and four independently verified ZIP CRC, SHA256, exact source hash/size and PNG size/hash:
| Version | Run | Artifact | ZIP SHA256 | p14 SHA256 |
|---|---|---|---|---|
| V2.1 | 46199197018 | 15284434635 | b50e4b1955e960f3f70a2939cc0356bc7fd99b16741427505bfd0a43acf4481c | 61309008ea12024451f6f679ef2aa1ed1d758542152c749ad2d85e0d9bffbcfb |
| V2.2 | 46199206993 | 15285170846 | a88a4aea43221327aad079ccf26d57ac5d38733636ecb6609f9bd715cd754110 | 847b2f3c1f6345741f338b6f5d1695a952adc71c9cc0f8458f9ebe3814288a83 |
| V2.3 | 46199217370 | 15285300691 | fa3d5246b38cc976092935d4db6e40a5dddb3e73fc9efa323eafc2c850556dbe | 1158d69c5e0d8b272ecbaab9a90bdea5cde2d5a8c14cc505bb492fc04879cfb1 |
| V2.4 | 46199226540 | 15284504087 | 6a8dea0ee7fa1a74f952f7296a3e8eb48daca1b75025d4ce4e823112421357ab | 13a98529c00899233902162f39af25822bf22eb3682387dbe9735658a058e559 |
Reused TVS-001 artifacts 15283871674 / 15283831341 / 15283757726 / 15284090445 (ZIP hashes in TVS-001 report; independently rehashed again, CRC and all 19 PNG hashes verified). All eight p10/12 overview pages and three p18 history pages visibly inspected again. Four p14 bodies read side by side. Total 15 relevant visible pages; 23 PNGs hash verified.
- V2.1 p10/12 lists three StopPoint operations; p14 §3.1–3.3 old headings, Table 1 old response heading and caption, Table 2 old data heading/caption, old actual data/stop rows all correct for exact V2.1. Not affected by rename residue.
- V2.2–V2.4 p10 German and p12 English §2.2 retain GetCurrentStopPoint, SubscribeCurrentStopPoint, UnsubscribeCurrentStopPoint despite p14 §3.1–3.3 corrected tariff headings.
- V2.2 p14 §3.1.2 Table 1 stale GetCurrentStopPointResponse structure label AND caption, actual CurrentTariffStopData element and display type current. Table 2 stale CurrentStopPointData structure label AND caption; actual CurrentTariffStop row current.
- V2.3 and V2.4 p14 Table 1 heading/caption and Table 2 caption remain stale. Table 2 actual structure heading corrected to CurrentTariffStopData in V2.3, retained in V2.4; data rows already current. Thus V2.3 partial correction not total, no regression of corrected heading. All versions share English technical body, separate DE/EN overviews.
- p18 §4.1.2 in V2.2–V2.4 records rename with rationale different semantics vs CIS. §4.2.1 in V2.3/V2.4 claims §3.1.2 corrected to match XSD, no XSD update needed. Bilingual headings, English history text, not independently translated claims. Actual body overrides full correction inference. Separate truncated flow operation DRTVS21-003 and NMToken DRTVS21-001 remain separate.
## Exact schema boundary
Freshly fetched official V2.1 service f6497e6469b82ee19b185c4de749d13a7ca60bed (old global root l7, group l16, response type l26, data element l28, data type l32 and nested field l35). Official tags V2.2 and V2.3 both exact V2.2-named service 5a4be2b2ba66860f035777ec0458dba0790880e1 with corresponding tariff identifiers at same lines; separate named V2.3 candidate b17591c5b067254dd3e2260f3ef2acd2e18394a9. Selected V2.4 candidate 34b18b8c874e325dd923b366a72bb0ebee32e59e and upstream master 291f41518fd48cd9dcc9f285cf9b5fec7dd72159 same tariff names at lines 7,17,41,43,47,50. Common V1.0/V2.2/V2.4 blobs rechecked; exact closure pins in EV115. No official V2.4 tag and incomplete upstream dependency per TVS-001 prior authority review; catalogue boundary reused. V2.2 first affected official, V2.4 latest affected PDF and candidate context, no later correction established.
## Executable test design (pending)
Full valid stop data and error branch, old/new root/type/group boundary, stale/future name cases, wrong nested field, wrong root or data plus malformed body, two wrong names, empty and unrelated roots. Test-only advisory predicate only exact affected official V2.2/official V2.3 via same V2.2 and candidate V2.4; sole decisive rejection of stale global root or stale direct data wrapper with otherwise valid candidate response established by a counterfactual one-name test. No advisory for correct historical V2.1, separate V2.3-named candidate or multiple/unrelated errors. Actual data row already correct: stale nested stop field excluded. No HTTP endpoint or generic subscription alias inferred. No actual XML rewrite, runtime implementation, or XSD changes.
