# Phase C — SystemDocumentationService V1.0: Base V2.0 direct duty source completion

2026-12-07. PHASE-C-SDS-V10-TRANSFER-21. Parent a0debecb09ecb7ee7caf90bf8c247ddede1f9bc6; renderer 47738300168 and handoff 47738300139 SUCCESS on exact parent.

## Independent original evidence

Artifact 16025190365, 1899225 bytes, independently computed SHA256 1ca13b43668c6c6b73d7ce0d8fa4933b78614593133091fabb51fc55ab51e307 matches GitHub metadata; ZIP CRC clean. Manifest VDV301-2_BASE_V2.0, official https://www.vdv.de/301-2-sds-v-2-0.pdfx, SHA256 fc67ed1c028cfc3815fbd03dd10e7027f0babbc21145da930289b93527e77f37 /2374295 bytes, 115 physical pages, evidence run33752224704. All 11 requested PNGs independently matched size/hash/full decode/dimensions 1323x1871 and were individually visually read. Printed and physical numbers agree. Raw PDF not locally rehashed.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|41|235891|25f9d09db59b0e6f183a088a367a8137ca9bd76b3e29188531fb708da2acca52|
|42|167837|a1ed74099c3b0a59aa01924543d1d95130167a457ec652973778ebd6f5e0c713|
|43|160272|e39302a0c77651615c328dca7f49515f352898e8251e59d1c768fa0cdc589020|
|44|171146|9b1a2a44b0dfdfb33d163d8fd7c31466ebbaa59f3634abe5ab20bc4825f5fe61|
|45|136900|27c4adc31e7ea9b450fce99a415fc15898ea16ec712b58199bcb717b4f99dadb|
|46|199699|19156efa140966e5d0accde65e7eb5b38c178d31dd25e0f72428a87b3a3508a4|
|47|192242|39142ed9c0e11b98b7466fdc49b1f2712be22dcf330ba7da212abcc9f931901d|
|48|163287|41b224e412e01c45bb9fb5d26a1cbeb451b8d3a6fbf3384b5e68c57a79b7c5d2|
|57|124759|3abe26d8928e3caf0ebb86d6ac087cdf39e5f730adabd0d4649af8ca0cbc8786|
|58|258957|1d656c01ff725ac17ff15d6db2d86ab7642151293ce28f95962cf94dd2420474|
|59|265096|0b89a8316effb1aaa491397e2165faca627bdd169e554d0215ea5add0e2f40ca|

Cumulative SDS-specific 15 distinct archives, 172 verified PNG entries / 170 distinct source-page pairs (two repeated Base V2.0 entries), 163 actual visual views / 159 distinct visually inspected source-page pairs (four repeated EN service pages).

## Direct clauses and scope

- pp41–42 §§4.1.1.1/2 explicitly POST with data and GET without data, all Get operations HTTP-GET. pp42–46 §§4.1.2,4.1.2.1,4.1.2.1.1–3 naming, Set/Get and subscription changes, avoidance of needless polling; p47 §4.1.2.1.4 termination requires another operation. No automatic probe, callback ACK or delivery interval inferred.
- pp47–48 §4.1.2.1.5 both language bodies describe parameter-dependent Retrieve, not subscription. Both boxed RetrieveLogMessages examples preserve the parenthetical requirement for the last ten log entries, DE p47 and EN p48. This corroborates historic EN p34 and DE p33. Not an unconditional exact-ten response, retention cap, ordering, count-range constraint or unsupported-operation encoding. The general no-parameter sentence must not override selected SDS request mandatory InformationType and NumberOfEntries. p52–53 previously verified §4.1.3/4 distinguish conditional triplet and parameterized Retrieve. No final independent Retrieve support classification from contextual example alone.
- p57 English continuation §4.4 response exclusive Choice of data or free error message and conditional type naming; not independent global root authority.
- p58 §5/§5.1/§5.1.1 German body requires a system configuration listing participating devices and required services/versions; configuration creator responsible for consistency. At foot of p58 explicitly names SDS and GetSystemConfiguration as provisioning operation. p59 continuation manufacturer-specific storage format/location but contents accessible/changeable via SDS interface. English p59 independently names GetSystemConfiguration and explicitly says contents can only be addressed and changed via SDS interface. Preserve language nuance: German does not contain explicit only; English does. Neither sentence names StoreSystemConfiguration, despite positive functional editability evidence. Separate exact Store request/response contract and functional duty from unconditional operation support or authorization.
- These direct provider clauses corroborate DE V1.0 p39 §5.1.1 and previously verified startup procedure p70, named request p76, diagrams pp78/80. Adjacent static-assignment exception pp67–68 and scoped exactly-one pp68–69 remain controlling for architecture. No retrojection of later exception into historical publication or unconditional manufacturer verdict.

## Next bounded step

Request VDV301-2_BASE_V2.1 pp41–52,59–67,75–76 (23 pages), navigation targets covering missing general operation/transport, direct configuration and intervening architecture clauses. Pin 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a /2671005 bytes, evidence run33752224704. Prior exact archive16000203032 (4093947 bytes SHA256 de597e1c4721b87fd04b6d0579301ce63640079ca19e02c7f9da6598e58cc675) covers pp53–58,68–74,77–81,114–115; reuse after independent hash/CRC/manifest/PNG verification and visually read relevant body. Page ranges are navigation targets until visibly confirmed. Then missing historical EN p39 and final scoped operation duty assessment including canonical condition expressibility. No new IDs, aliases, XSD/catalog/registry/runtime changes or new instance tests. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. Full gates and checked ai-mem milestone only after accepted transfer.
