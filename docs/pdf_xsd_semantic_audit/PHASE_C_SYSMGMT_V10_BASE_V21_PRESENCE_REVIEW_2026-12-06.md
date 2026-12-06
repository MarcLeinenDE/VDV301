# Phase C — SystemManagementService V1.0: Base V2.1 architecture and convention review

2026-12-06. PHASE-C-SYSMGMT-V10-TRANSFER-20. Exact current parent ba0d183918dea518ddeb09cfd4cf2b8f1f099247, final handoff 47679774653 SUCCESS. V2.1 renderer 47679708382 SUCCESS on its exact request commit a9d23175ab0f34b51098365e37df58e81aa9b66e (handoff 47679708374 SUCCESS). Subsequent correction changed only the V2.0 report p77 hash transcription, not the V2.1 render request or source. Fresh inspection of V2.0 archive 16000190115 manifest confirms corrected p77 hash 85bdf757caadec57c46b8783f9c235d1d53e34a3624762090dc7b52cb6c1c3f2.

## Verified original V2.1 archive
Artifact 16000203032, 4093947 bytes, SHA256 de597e1c4721b87fd04b6d0579301ce63640079ca19e02c7f9da6598e58cc675, locally computed and matches GitHub metadata; CRC clean. Exact source VDV301-2_BASE_V2.1, official https://www.vdv.de/301-2-sds-v2-1-basicservices.pdfx, 130 physical pages, SHA256 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a / 2671005 bytes, matches canonical pin (33752224704). No fresh local raw PDF SHA. All 20 requested PNGs size, SHA256 and complete PIL decode/dimensions 1324x1871 verified; all 20 actual pages visually opened in ten paired page views. Printed/physical page numbers match, footer 07/2018.

| Page | PNG SHA256 |
|---|---|
|53|04ae62965ef87ce9c6dbf0e70773e24dc8efbf1b512d8f95755571ce017f6bce|
|54|37915fc01c566fa4c77fe1c13ee31f5f1c380adcaa695afcdc0f30a8cb008f64|
|55|00c2f28f2e2d6f55dd2a1922944c5569a4b0d9027e6b8ee2dacf90bd1da7f7b0|
|56|5608ed784b37211e1dc39190eb6877247def036021d0c9e4a00d522d5866cda5|
|57|6de02f529a4f17a8372d856fbd969e0818de70cc7c7eda7a126d8749f5b5e12a|
|58|9db06f1203e410bfdfda136630f96f5405188870d3bf78a76c04b15c69e4d78a|
|68|37d94f1577d41ca736c84dcc145538c9d5ae8363e93b6529e3794a707f008caa|
|69|8dc269da00538150a56274e410e4e171591d48dd786180f12fd60a3fa8e28202|
|70|105121751ae04247b9712b4c8b25bbfbb553ae0efaaf8cf377172a069355c2fd|
|71|1c93b0d6afb4443d92fafa797208385fe0a2dc7c31b33396164d31cf3474f40b|
|72|b574b562a2103eadc4a91c298aceb158b05e60d11fe2266614babea4033f763b|
|73|d2e854fdd45130b26cbce686cb18106fafcf3f0de31f398e02383d02b77405e4|
|74|edef35dcd5e21887587e1fb2e239efcce00f7b93bf5c68e807fd91b93819d183|
|77|44bfa63a9888b841a63359a61bb38ea6ce27dfb17c2e1e7cd8db349f19a9f3a1|
|78|5e4aad2e6ec139009bcf5b77c30a56bed31c0a6b6de418de0e4c6074b3fa9690|
|79|9ea4210cd2be49c62f4a8eb2238a92f4eb0dff72e054c250ddc67f7e1818ad6f|
|80|4c2d87cb87f035fe92684b51f14bfeda72e608311e234b75a809d1ba4e5b0405|
|81|73e96152b4547ee03894fa09b2fc68cca291e42a578c15de925fb6ff71856c83|
|114|024328c0bec86770aae3c3f9a30150902e65920e62860b3521b366f75766040f|
|115|0eb9829d55189ab4b83ad903f1f45d2139bacf3ef11d41f103360bf822de48ee|

Cumulative SystemManagement transfer preparation: 25 distinct render archives, 201 verified PNG entries, 117 actual page views / 116 distinct source-page pairs (EN p47 repeat). No new counts for previously inspected V2.1 inventory/details pp116–118.

## Architecture scope and strongest counterexample
- p68 actual §5.2 Das Konzept des Systemstarts German introduction explicitly limits the following concept to systems where functionally equivalent services can be provided by different devices as needed, requiring central control/configuration. German boxed Best Practice permits omitting both SystemManagementService and SystemDocumentationService where service-to-device assignment is static, never changing during operation. English boxed note at p69 confirms that exception. The explicit minimum-one exception independently persists from Base V2.0; it is not evidence that every operation of an actually provided service is optional.
- pp69–70 actual §5.2.1.1 DE/EN exactly-one DMS on every device, exactly-one SDS and SystemManagement on one device each after all devices and automatic base service startup, no additional instance. Read in context of the adjacent explicit exception. Not a universal minimum for every architecture, not per-device SystemManagement, not a transient/powered-off state requirement.
- p115 actual §7.3 Dienst SystemManagementService and English SystemManagementService: start configured services, monitor all devices/services, publish their states; automatic startup on configured host. Only one SystemManagement instance, connects to only one IBIS-IP version of SDS, parallel management instances prohibited even across versions. Maximum-one remains distinct from architecture-dependent minimum. HTTP service. German broken chapter reference not repaired by inventing a locator.
- pp70–74 §§5.2.1.2, 5.2.1.3.1–4, 5.2.2.1–3: DNS-SD publication incl name/version/protocol/host/port/path, central management requests SDS configuration, queries available DMSs, maps identity to addresses, stores missing device/service error state and invokes DMS StartService for configured further services. These are client duties on DMS/SDS, not independent SystemManagement provider endpoint duties. p74 subscriber system-state recommendation is not an unconditional client duty.
- pp77–81 §§5.3.1.3 and 5.3.2.1–3, Abbildung 5 p79 and Figure 6 p81: example DMS queries and periodic status retrieval; service Y uses SMS/SubscribeServiceStatus and SMS/ServiceStatusResponse. SMS denotes historical SystemManagement, not SystemMonitoring. No independently established mandatory support of all six operations from an example, no inferred callback root/ACK/heartbeat or unconditional client duty.

## General conventions and authority boundary
- p53 §4.1.3 Get/Subscribe/Unsubscribe (DE/EN): Get implies Subscribe and/or Unsubscribe wording; each Subscribe requires counterpart Unsubscribe and Get, and vice versa for Unsubscribe. Preserve existing direct-clause and closure logic, no unconditional family existence baseline, no pooling across provider/profile/family/role, no invented roots. §4.1.4 pp53–54 distinguishes bodyless current-data Get from parameterized Retrieve; §4.1.5 p54 state-changing Activate/Deactivate, §4.2 UDP distinct scope.
- pp55–56 §4.3.1 five states incl starting. Status individually requested from DMS and periodically requested by SystemManagement; not a request TO SystemManagement. Exact selected V1.0 enum remains unchanged; later documented starting does not supply a selected V1.0 lexeme.
- pp56–57 §4.3.2 network error handling vs XML error response vs field ErrorCode; wrong-address HTTP 404 not proof of unsupported operation. pp57–58 §4.4 response exclusive choice of data and free error message, conditional naming convention; no dedicated unsupported-operation code or callback ACK established.
- p114 SDS StoreLogMessages response explicitly refers to the general structure intended for data transmission. This is separate positive operation-level evidence, not a basis for inferring an ACK for SystemManagement notifications. Adjacent RetrieveLogMessages response choice confirms operation-specific context.
- V2.0 and V2.1 explicit static-assignment exception now independently verified in both languages. Original EN 2014 and DE 2016 singleton statements previously inspected; the earlier introduction preceding the singleton needs direct source inspection before concluding the historical exception boundary. Downloaded archive inventories 15421165680 and 15986920337 checked: neither contains the respective immediately preceding EN p42 / DE p43. No new visual credit for those archive checks. Older raw archive reacquisition previously returned 404. Request exact EN pp40–42 as navigation targets before previously reviewed p43; subsequently inspect DE pp41–43, use actual body headings. No retrojection or negative absence claim before reading.

Next: verify original EN boundary, then original DE boundary; compare architecture-dependent presence, six individual obligations, two conditional families separately; then independent module/catalog/shared model. Counts unchanged 10/39,223/189/161/62,47 groups,192 IDs,0 automatic probes. No XSD, aliases, runtime, catalog, finding changes; no new XML tests. Full gates and ai-mem only after accepted milestone.
