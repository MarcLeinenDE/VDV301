# VLS-005 source-locator and version-boundary review

Status: **gate_pending — original body and version boundary verified; full gate pending** (2026-11-29).

Starting terminal HEAD 9b6516f58b04c442baf3546482db337ba9177ec7; 180/192. Final schema 46278617320 and handoff 46278617321 both SUCCESS at exact HEAD; ai-mem PR #481 merged and memory entries read back. Canonical semantic entry and correction overlay inspected: likely_pdf_defect/high, documentation-only info, runtime_match not_applicable. No runtime mapping entry. Do not revive invalid-negative-cardinality premise.

## Exact original evidence

V1.0 archive run 46274928177 artifact 15315314358 ZIP SHA256 05269ca54d8025a663fc4b036b65d10af0b55d0cffc3f6f784d6081e21f16441; source manifest f535673427ff8f495102e1fc7723ca157408949b981572c4342b862f6d9c2a3c / 1166329 bytes. V2.0 run 46275111187 artifact 15316100074 ZIP SHA256 3420df1499b739d5fab586ebbb9328357a240c42e7e08f7f76195424512a0e52; source manifest d75a543c138f21c4ad370925ca7f306bcde7d692ce793ddc1d51bdcf6032787b / 1218788 bytes. ZIP integrity clean, all six PNG SHA256/size/dimensions independently matched. Six original pages visually reread.

| V1.0 page | PNG SHA256 | V2.0 page | PNG SHA256 |
| --- | --- | --- | --- |
|39|fcb8125c6c35f6086cec6e8ab6ec4473e294151356199b52269e3acb68d967c5|36|e159fc91752682916e30457345cb5543b3b0e8d98dfa5b4d615f65fd411ecc94|
|40|50a0820a1290eba07da9bccd199148a5443723deeac36bd6e4c94267433ee9cf|37|2dbea5755309995871aa8a70263e7ecb8bde4dec0978c5053508ed26b22d225b|
|41|68866e5cdf649966dd619a50f995ad0e6452c7399a7513da4bac5917d47be08b|38|917e3202b1cf962f679c1172dcd13d3304d573455a1717113b5050d31074a30a|

Both V1.0 p39/V2.0 p36 §3.5.1.2 Response Table 6 has a single merged -1:* cell spanning ListAllLiveStreamsData and OperationErrorMessage, no visible a/b prefixes. The visual group is recoverable, not proof of executable ambiguity. Table 6 wrong reference to Table 3 rather than actual Table 7 remains separate contextual observation. Both V1.0 p40/V2.0 p37 Table 7 LiveStreamData shows CameraCurrentState and VideoCodec with separate -1:1 cells, no lower-case labels or merged group spanning them, other twelve members plain 1:1. Both V1.0 p41/V2.0 p38 actual Tables 8/9 list three state and five codec datatype values, not XML element alternatives.

## Independent notation authority

Raw original base PDFs recovered from archived run 33752224704 artifact 9892036202, ZIP SHA256 263b468f0d5752fa160e7d03e5097482c49e3e56650c8b33d014cc0cf5297030 independently matched and ZIP clean. V1.0 DE raw SHA256 2214b36f83cfcac7fade934fa8b2bfc866a84be85f2f8b615957972238f2ed75 / 1790447 bytes; V2.0 base raw SHA256 fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 / 2374295 bytes; matches canonical historical pins. Fresh local 160 dpi PyMuPDF renders, all seven original pages visibly inspected:

| Source/page | PNG SHA256 |
| --- | --- |
|V1.0 DE p51|b53e4f140bd89a183651e41d5f9dfee4c982525b389f382a9ffd0ce07f9baedb|
|V1.0 DE p52|c003120db827b440b3c047bcabe3d11be8f3a03eacaefb3f17843ebf6f0fc850|
|V1.0 DE p53|721415e441e61e7a898023ac11ba7181a5200c4fc842bc3e9a395266f44cb149|
|V2.0 p84|6422c49fddfd3a1b75599e0cf767dba11ef55cf159b53d74b0ce2a4faf8afdfe|
|V2.0 p85|d14b932a8f59048f0b85d434a946c1d127c1f4bd7271a4f844e1b1d8671dd3c6|
|V2.0 p86|3e64fe4a5f55dbd7b494445652d8afed29c7822a3a754c5e37018c70e755d365|
|V2.0 p87|17ca793914651df3d0cfae9629bb3d27ac21ba2c5003543abbd3243a6c7a33e9|

V1.0 DE §6.1.3.3 p52 and V2.0 DE/EN §6.1.3.3 p86 explicitly define prefixed minus as XML choice and lower-case letters as list of element alternatives. V1.0 DE pp51–52 actual Table 5, V2.0 DE p84 actual Table 9 and EN p85 actual Table 10 show a ContinuousMode and b IndividualMode with merged -1:1 and separate datatype values. §6.1.3.4 V1.0 DE pp52–53, V2.0 DE/EN p87 treats enum values separately. V1.0 DE convention predates VLS V1.0. No fresh separate V1.0 EN base notation claim. Shared English technical body of each VLS edition.

## Disproof and authority

Exact branch and upstream VDV-301-2.0 service/Common/Enums contents and Git blob identities compared: d8c52f5de9ef3f5915524fef12da11eabf0ca041, 8608e3dcd665c197c34da7f6ec6af5a3758da164, 27e3c183b00381d959622d13c10543123af8eef6 respectively. Service L33–38 outer choice and L39–56 inner choice separate; L8–23 named enumeration simpleTypes. Counter-hypotheses: Table 6 group is evident despite absent a/b; Table 7 may intend selection among enum values or redundant singleton choice. Base example and datatype convention separate enum values and XML element alternatives. Singleton choice not expressly prohibited; no inferred repair or new acceptance/rejection claim. Retain likely_pdf_defect/high, documentation-only info, no runtime mapping; VLS-002 exact V2.0 executable mismatch independent, EV-103 existing evidence. No new XML tests, XSD mutation, SDK implementation, semantic or runtime mapping changes.

## Scope

VLS V1.0 first and V2.0 last available affected publication per VLS-001 checked catalog (cached retrieval possible), no intermediate or corrected successor established. V1.0 strict service XSD unresolved; V2.0 XSD contextual comparator only for VLS-005. Thirteen material pages visually checked, three ZIPs verified, six archived PNGs verified and seven fresh local renders. 181/192 recorded pending full gate; no new finding identity. VRS-001 only after full closure and Memory PR.
