# Phase C — TVS V2.4: original reference correction backcheck and final checked publication boundary

2026-12-13; PHASE-C-TVS-V21-TRANSFER-36; parent 64f46e87289fb4dc8e547ce8740856153ed45e2b. Render49139842454 and handoff49139842449 independently verified completed SUCCESS at exact parent.

## Actual TVS archive

Artifact16686553635 downloaded, 964757 bytes, locally computed SHA256 8fe7abe3143ae9d01c7dce7f690a933ab3551fc1a518ae394f44309704b16b56 equals API digest, CRC clean (9 entries). Manifest TVS_V2.4, official URL https://www.vdv.de/301-2-16-sde-v2.4-ticketvalidationservice.pdfx, SHA256 e7caca3de444b3eca15d539572cd4b896e56e5bb608b4827211b51be0ad56c51,864860 bytes,pin33264912909,22 physical pages,160dpi. All7 PNGs14–20 verified independently byte length/hash/dimensions1323x1871 and PIL verify plus full pixel decode; all7 actually visually opened in three paired images and p20 individually. Raw PDF not locally downloaded; renderer pin verifies original bytes. Printed page numbers equal physical, footer01/2023.

PNG hashes:
14 13a98529c00899233902162f39af25822bf22eb3682387dbe9735658a058e559
15 785732f4e7b67cd1a42d81a3c7859f589358736dc65555b5d75836e51129786d
16 8db921b12ec7974db4f8973e1e64186b9f08ee939349e8a485e90075c834f521
17 d69e3444a670beb44f6e21369da584fcb741016223b07058e66dba7b67ac4dd2
18 3215546f191ba36670a44b54572048a9a84adaed5dd5fcd89eb5dc21ca5f4841
19 9cffa9a533254f5c7e57e5158df25f43dc4adadba7acbc8455f14840286a76f1
20 6053d08b215a9b3651f34dc5dd39a8b0ae527cdefac643f840afbc370de56f2f

## Actual Common V2.4 comparison

Downloaded both previously verified CIS source archives:16283542720 (4985499 bytes SHA256 373fad6c00818a6d776f5c10cf3b08e7d7563ff4bd501812a79ee5e59f0bd612),16286268950 (4591813 bytes SHA256 21c111e2081c478a53a2773abb2413e41a359ddc38be85b53a9dc1a7cd69f4e1). Both independently rehashed and CRC verified. Both manifests COMMON_V2.4 SHA256 01c233239d6d488dd814e3c9fc2a21841913298ef25442a21ab9208c4120452a,1689647 bytes,63 physical pages; all63 PNGs1–63 size/hash/dimension/PIL verify and full decode checked. Thirteen pages actually reopened in this cycle:28–29,33–38,41–45. Other50 pages technically checked only. Footers01/2023. No new raw PDF download or instance tests.

## Actual V2.4 correction results

p18 §4.3.2 claims document(2) links corrected. p20 reference(2) STILL explicitly names Common data structures and enumerations,05/2017. Ref(1) Base Services V2.0 02/2018 and ref(3) system architecture V1.0 01/2014 unchanged. p19 table directory only navigation. Count literal reference occurrences in actual pp14–17, not history or TOC.

| Locus | V2.1–2.3 literal chapter | V2.4 literal chapter | Actual Common 05/2017 correct chapter for named target | Actual Common V2.4 target and correct chapter |
|---|---|---|---|---|
| p14 T2 StopInformation |2.50|2.51|1.48|p34–35 §2.51 T51 StopInformationRequest; correct p33–34 §2.50 T50 StopInformation|
| p14 §3.2, p15 §3.5, p16 §§3.8,3.11 Subscribe (4) |2.54|2.55|1.51|p35–36 §2.55 T55 SubscribeResponse; request p35 §2.54 T54|
| p14 §3.3, p15 §3.6, p16 §3.9, p17 §3.12 Unsubscribe (4) |2.60|2.61|1.57|p38 §2.61 T61 UnsubscribeResponse; request §2.60 T60|
| p15 T4 TicketRazziaInformationEnumeration |3.24|3.24|2.23|p45 §3.24 T88 literal target correct|
| p15 T6 LineInformation |2.31|2.31|1.31|p28–29 §2.31 T31 correct|
| p16 T8 RouteDeviation, literal wrong type RouteDirectionEnumeration |3.20|3.20|2.19 literal direction|p44 §3.20 T84 direction; correct deviation §3.19 T83 (TVS-002 separate)|
| p16 T8 DoorOpenStateEnumeration |3.9|3.9|2.7|p41 §3.9 T73 correct|
| p16 T8 VehicleModeEnumeration |3.26|3.26|2.25|p45 §3.26 T90 correct|
| p17 T11 TripInformation |2.57|2.58|1.54|p37 §2.58 T58 TripSequence; correct p36–37 §2.57 T57 TripInformation|
| p17 T13 new ShortHaul CurrentTariffStop (StopInformation) |absent|2.51|1.48|p34–35 §2.51 T51 StopInformationRequest; correct p33–34 §2.50 T50 StopInformation|

Ten of fifteen inherited occurrences were changed (one StopInformation, four Subscribe, four Unsubscribe, one TripInformation); five inherited chapter numbers unchanged, one new ShortHaul reference. **All sixteen** V2.4 occurrences still fail literal cited 05/2017 numbering. Even hypothetical substitution of contemporaneous Common V2.4 leaves three occurrences pointing at wrong named structures (two StopInformation rows, one TripInformation), and eight subscription-establishment/termination passages link response rather than request chapters; they describe data structures used to establish/terminate a subscription, not expressly acknowledgement structures. Preserve that wording nuance: the eight references do not lead to the relevant request definitions, but no claim that response chapters are irrelevant in the overall protocol. Thus eleven occurrences do not identify their named structure or relevant request target in actual Common V2.4; five align with literal names, including the separate wrong-type issue TVS-002. New numbers align with previously verified Common V2.2 chapters; cannot infer unique intended edition or author intent. Common V2.3 structural numbering corroborated in prior CIS V2.3 body report, not freshly visually reopened; not required to prove the explicit 05/2017 mismatch. The correction claim is partly realized at chapter-number level, not a fully effective correction against the named publication or same-era Common V2.4. No silent source substitution.

## Checked edition boundary and disposition

V2.1 first checked dedicated publication,15 occurrences; V2.2 15; V2.3 15; V2.4 16. Total61 actual reference occurrences in four independent byte-pinned official PDF editions. Earlier/later dedicated edition not established in previous catalogue check documented in SOURCE_LOCATOR_REVIEW_TVS_001_2026-11-28.md; no universal absence claim or fresh catalogue lookup in this cycle. Latest checked publication V2.4 remains affected, no complete corrected successor established. One shared dated-reference/numbering problem, not61 new findings. V2.4 official PDF is documentation authority only, not official executable release. V2.1 selected XSD Common/Enums V1.0, V2.2 and official V2.3 selected V2.2, V2.4 candidate remains distinct. No change to roots, names, cardinalities or runtime result.

Prior full192/12 targeted semantic and supplemental scan in PHASE_C_TVS_V21_COMMON_REFERENCE_COMPARISON_2026-12-13.md: existing seven TVS IDs cover enum type, stale renamed names, spelling and candidate group omission; none covers dated reference mismatch. Distinct from TVS-002; even correct literal chapter pointing to wrong direction enumeration leaves type defect. No new claim of exhaustive all historical paraphrase dedup. Active disproof: literal dated bibliography remains visible, repeated references in actual body are not navigation artifacts, chapter numbers tested against actual target pages. Substituting later 2018 or 2019 publications only demonstrates alternative navigation, not justified edition selection; actual V2.4 numbering shifted back. No XSD instance can detect bibliography or chapter-reference defect. Evidence supports confirmed PDF documentation defect and no runtime diagnostic, no manufacturer verdict, no executable test pretending to prove a documentation error.

DE diagnostic draft: TVS V2.1–V2.4: widersprüchliche Common-Querverweise. Die vier Originalschriften nennen Common 05/2017, verwenden aber abweichende Kapitelnummern. V2.4 ändert zehn alte Nummern und ergänzt einen Verweis, behält die falsche Datierung bei; auch die zeitgleiche Common V2.4 führt bei mehreren Verweisen zu anderen Strukturen oder zu Response- statt Request-Kapiteln. Dokumentationsfehler getrennt vom ausführbaren XSD-Profil behandeln; keine Versionssubstitution, XML-Ablehnung oder Laufzeitdiagnose allein aufgrund der Querverweise.
EN diagnostic draft: TVS V2.1–V2.4: inconsistent Common references. Four original publications cite Common 05/2017 but use different chapter numbers. V2.4 changes ten inherited numbers and adds a reference without updating the cited edition; several references also lead to different structures or response rather than request chapters in contemporary Common V2.4. Treat as a documentation issue independent of executable schema selection. No version substitution, XML rejection or runtime diagnostic based on these references.

## Registration representation blocker and next action

Actual supplemental policy v0.1 read, allows versioned expansion for other dispositions; actual tools/validate_supplemental_findings_v0_1.py read. Current validator requires normative_authority=selected_xsd, every version_scope authority=official_release with nonempty xsd_profile, selected XSD locators, and nonempty table numbers for every PDF source locator, even context_verified. This issue is independently documented across four official PDF editions including candidate-only executable V2.4; bibliography and subscription prose have no table number. Do not mislabel V2.4 as official executable, truncate verified scope, invent table or XSD locators, or force a context-only PDF claim into selected-XSD authority. No ID allocated. Preserve all v0.1 records and historical frozen192. Prepare explicitly versioned representation/validator extension restricted to documentation-only evidence with exact PDF pins, optional table locator only for genuinely table-less body loci, no executable profile or XSD override, and strict no-runtime disposition; retain existing checks and add negative controls. Full regression and handoff required before registration/acceptance. This is a governance/representation work decision, not a change to an audit finding or XSD, and no existing gate weakened.

Accepted24/39,389 recorded/346 reviewed/163 terminal/226 unresolved,88 groups,17 exclusions,5+2 unpaired Gets,3 UDP N/A,0 probes; historical192, supplemental12,77/115/0 runtime unchanged. No registry, SDK/runtime, XSD, device, manufacturer verdict or ai-mem mutation. Continue Base V2.0/V2.1 conventions and wrappers after reference registration and required gates.
