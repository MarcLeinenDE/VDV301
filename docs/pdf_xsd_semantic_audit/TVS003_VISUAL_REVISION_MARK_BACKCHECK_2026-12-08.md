# TVS-003 — targeted visual revision-mark backcheck

Date: 2026-12-08. Parent 1e2f71afb7ca33247f350aa4d704c8ae3bffc699. Previous DR3012V20-003 final schema48148884836/handoff48148884809 SUCCESS; final archive16209297963 locally downloaded, size102968, SHA256 6d3bb597a4fc10c43441757ae76e20c7cb8d8c41f5ebad517975e40176b4ff07, CRC clean,56 entries,27 CSV/27 status zero. ai-mem F-20261208-339 PR897 merged 31211a11489749a68428fe38db0c13606a16154e; index and fact reread, cleanup issue898.

## Exact pinned source archive verification

Reacquired all eight actual archives from the original TVS-003 and TVS-001 reviews (2026-11-28). Initial V2.1 p14 download transient server disconnect; retry succeeded. Independently computed ZIP SHA256 and CRC, matched the eight previously recorded hashes. All 23 PNGs size, SHA256, dimensions and full decode checked against the manifest; each manifest source ID, SHA256 and size matched existing pins. No fresh local raw PDF bytes; exact-byte source pin verification performed by original renderer.

| Source | p14 archive / SHA256 | Overview/history archive / SHA256 |
|---|---|---|
| TVS V2.1 | 15284434635 / b50e4b1955e960f3f70a2939cc0356bc7fd99b16741427505bfd0a43acf4481c | 15283871674 / e6afacd1a41905d5baf7030f9ba45704e711fb7eabb8de644cd193cde529ad82 |
| TVS V2.2 | 15285170846 / a88a4aea43221327aad079ccf26d57ac5d38733636ecb6609f9bd715cd754110 | 15283831341 / ef7c600900541abd6491b2fb38a2e8d420daa39e330dcb5a2255f1911193d101 |
| TVS V2.3 | 15285300691 / fa3d5246b38cc976092935d4db6e40a5dddb3e73fc9efa323eafc2c850556dbe | 15283757726 / fcf319025f851385e0fb043ad259446fa67eec7a7281839b5b93e1076fd49443 |
| TVS V2.4 | 15284504087 / 6a8dea0ee7fa1a74f952f7296a3e8eb48daca1b75025d4ce4e823112421357ab | 15284090445 / 470408e5c909e8c93fff3af36c6177b16c4e3e34bbea2bacf7f9a71be93dbbff |

Source pins: TVS_V2.1 676c05d7615f2f2ce95ec4eb085428cb0c970a4226809566e8968200df69988d / 752652 bytes; V2.2 1915a1b12c24386e9a8ab5638fd88af6a442b5e42586b7b2d48f03e9a4205083 /785931; V2.3 74d9fd279e13f2661be24319c414ef9128b61c8fc6f30ea62b63f92f94ddbff4 /404383; V2.4 e7caca3de444b3eca15d539572cd4b896e56e5bb608b4827211b51be0ad56c51 /864860. PNG hashes and original run references in SOURCE_LOCATOR_REVIEW_TVS_003_2026-11-28.md and SOURCE_LOCATOR_REVIEW_TVS_001_2026-11-28.md; independently checked against all actual render manifests. Relevant 15 visual pages: four p14 full, V2.1 p10/p12 full, V2.2–V2.4 p10/p12 full-width §2.2 list + printed footer crops, three p18 full. Other eight PNGs technically checked only; no new visual credit for those.

## Active body names and strongest disproof

| Edition | p10 DE / p12 EN §2.2 | p14 Table1 heading/caption | p14 Table2 heading/caption | Actual data rows |
|---|---|---|---|---|
| V2.1 07/2018 | StopPoint, correct historical | GetCurrentStopPointResponse / same | CurrentStopPointData / same | CurrentStopPointData, CurrentStopPoint |
| V2.2 08/2019 | three stale StopPoint operations | GetCurrentStopPointResponse / same | CurrentStopPointData / same | CurrentTariffStopData, CurrentTariffStop |
| V2.3 02/2021 | three stale StopPoint operations | GetCurrentStopPointResponse / same | CurrentTariffStopData / CurrentStopPointData | CurrentTariffStopData, CurrentTariffStop |
| V2.4 01/2023 | three stale StopPoint operations | GetCurrentStopPointResponse / same | CurrentTariffStopData / CurrentStopPointData | CurrentTariffStopData, CurrentTariffStop |

All named overview entries, headers, captions and data rows visibly active/unstruck, no deletion/replacement marking. Leading list dashes are bullets; Table1 -1:1 is choice a/b, not deletion or negative cardinality. Table1 response data or OperationErrorMessage choice unchanged. Detailed p14 §3.1–3.3 names use TariffStop from V2.2. p18 §4.1.2 history V2.2/2.3/2.4 explicitly explains rename (different meaning from CIS). p18 §4.2.1 in V2.3/2.4 claims §3.1.2 is now aligned with XSD, but p14 shows only Table2 heading corrected; actual rows already correct in V2.2. English history text under bilingual headings, not separate German history claim. V2.4 §4.3.2 separately says links to document (2) corrected; no correction of stale names. Counterhypotheses: deletion marking (absent); full correction (contradicted by visible tables); distinct historical semantic concept (valid in V2.1, not later naming authority); old nested field documented as active after rename (false, actual rows already new). No CE-004-type refutation. Separate DRTVS21-003 flow name issue not rechecked.

## Exact XSD and executed regression

Re-fetched selected branch files and VDVde/VDV301 tag files: official V2.1 f6497e6469b82ee19b185c4de749d13a7ca60bed (old root l7, group l16, types l26/32, direct wrapper l28, nested l35). Official V2.2 and official V2.3 route to identical V2.2-named 5a4be2b2ba66860f035777ec0458dba0790880e1 (new names at same lines); selected V2.4 candidate 34b18b8c874e325dd923b366a72bb0ebee32e59e l7/17/41/43/47/50, upstream master 291f41518fd48cd9dcc9f285cf9b5fec7dd72159 same target names, distinct dependency closure. Separate V2.3-named candidate b17591c5b067254dd3e2260f3ef2acd2e18394a9 excluded from official scope. Existing release/dependency boundary retained, no new tag catalogue search. Prior final full archive16209297963 ev_115_tvs_v24.log actually inspected, 132 TVS003-rename OK and351 EV115 OK (includes exact profile/dependency blob checks, valid data/error, decisive stale root/direct wrapper, wrong nested field, malformed/multiple-name/unrelated cases). Tests are not production runtime matcher; V2.4 explicitly candidate only. No new targeted XML execution in this block; full gate will execute existing regression.

Disposition unchanged confirmed_pdf_defect, error_with_advisory on exact affected invalid response with sole decisive old global root/direct wrapper and otherwise valid corresponding response (test-only counterfactual). No alias, production rewrite, generic subscription or endpoint inference. V2.1 correct historical names, official V2.2–V2.3, candidate V2.4. No semantic/boundary/runtime changes. Supplemental source/body evidence only; full and final gates required before reviewed memory milestone, DRTVS21-003 then CIS V2.3. Counts unchanged historical192,77/115/0 runtime,16/39 accepted,316/282/163/153 operations,75 groups,0 automatic probes.
