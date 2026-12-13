# Phase C — TicketValidationService V2.1: original source review pages 1–8

2026-12-13; PHASE-C-TVS-V21-TRANSFER-36; parent 54d3cc7c41d999bc0583c4b31d1ad860445fcd89. Render49122464771 and handoff49122464801 both completed SUCCESS on exact parent.

## Actual archive verification

Downloaded GitHub artifact16680085670; independently computed SHA256 211cea993fd976442d5e66130be8a08d021aa7e7c48b11f08ba323fc360fefbb equals API digest; size643178 bytes; ZIP CRC clean, ten entries (eight PNGs, manifest, navigation). Manifest source TVS_V2.1, official registered URL, hash676c05d7615f2f2ce95ec4eb085428cb0c970a4226809566e8968200df69988d,752652 bytes, pin33248946083 match registered source; renderer reports 21 physical pages. Eight PNGs individually verified for exact SHA256, byte size and 1324x1871 dimensions, fully decoded. Manifest and workflow attest pinned source verification; raw PDF not independently downloaded in this turn. All eight actual page images visually opened, not just extracted navigation. Hashes:
1 395247407577d7e33420a33d9d24125507f24a974c221cf1d1a53f5bf938b6c0
2 ed34daf0b9be6a862949fde65563819712938c73e82b9cdba8830b6a648791a4
3 5101ab976d5b459a47f5e1d966825c1d12f502170434f41be20af9622a99e9bd
4 2dcb18661f4627e03aaf561a2192b97110f829fbbf6a6c266d060b03f094c998
5 5460da98d03f47066a5095468e634cfc98057fb3f2ef7223f7199cd71bd796e7
6 f6f5d53e53946107398f109cba4687000ebae86b0d78a7469c02b803acd6df5f
7 e781ee9a9e3a1755bfc21f3a5b16400d74406850d83a22546dd38ffea5afb2b9
8 d854ba656f53d3c2a1c6f9403b46a88019a544faca7799058db1f22ccc5b0daa

## Visible source observations

- Physical p1: cover VDV 301-2-16, 07/2018, TicketValidationService V2.1; no visible heading "Fehler" despite extracted navigation token; no finding inferred from invisible text. p2 blank. p3 title/edition corroborated; no operation rules.
- Printed p4 Foreword/Vorwort: paper-ticket validator control is the service purpose; bilingual framing.
- Printed p5–6 Inhaltsverzeichnis/Content: navigation only, points to DE overview/functional description pp8–11, EN pp9/12–13, shared operations details pp14–17, table list p18 and references p19. Thirteen numbered operation sections are navigation candidates, not an accepted inventory. Do not derive final locators from these pages.
- Printed p7 Abkürzungen/Abbreviations refers to VDV 301-1 rather than re-defining abbreviations.
- Printed p8 actual §1 Ausgangslage und Übersicht: explicit functional requirements for validator printing current stop and zone, line, vehicle number and direction, locking validation function (Razzia), and support of multiple validators in a vehicle. Normal provider role onboard computer. These are service/function-level mandatory requirements in the DE introduction, not yet proof that every associated individual HTTP Get/Subscribe/Unsubscribe operation is mandatory. Distinguish provider data provision from physical printing or lock behavior of consumer. No visible deletion or revision marks changing these statements. English overview and actual operation rows/details still to inspect; no invented per-operation obligations, no unsupported-response conclusion or probe authorization.
- p1–8 establish no new independent supplemental finding, no changed historical finding classification or locator credit. Historical report contradiction concerning SubscribeCurrentStopPoint vs XSD group remains explicitly open for reconciliation.

## Next original source block

Request remaining physical pages9–21 (actual PDF page count verified in manifest), including end matter. No duplicate pages or out-of-range request. Read both language overviews and actual technical body, including every relevant active table/row, source references and revision markings. Review matching exact Common V1.0/Enums V1.0 and general convention authority before operation-level obligation decisions; do not inherit later versions. Existing official tag blob matches preserved, no XSD changes, runtime implementation, automatic probes or manufacturer verdict. Accepted counts unchanged: 24/39,389 recorded/346 reviewed/163 terminal/226 unresolved,88 groups,17 exclusions,5+2 unpaired Gets,3 UDP N/A,0 probes. Historical192, supplemental12 (10 executable/2 context/0 implemented),77/115/0 runtime.
