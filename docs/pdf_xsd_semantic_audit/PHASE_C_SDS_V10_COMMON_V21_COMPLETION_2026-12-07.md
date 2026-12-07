# Phase C — SystemDocumentationService V1.0: Common V2.1 comparative body completion

2026-12-07. PHASE-C-SDS-V10-TRANSFER-21. Parent 93e0407b827eb91f985380598a721c76c22874d7; renderer 47724681439 and handoff 47724681351 SUCCESS on exact parent.

## Independent original evidence

Artifact 16018643041, 2967384 bytes, independently computed SHA256 6cff3cba5d418ca24e3b9c315cd18f5cdd0272af411fb9eede13a938bc379411 matches GitHub metadata; ZIP CRC clean. Manifest COMMON_V2.1, official URL https://www.vdv.de/301-2-1-sds-v2-1-commonstructure-enums.pdfx, SHA256 a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32 /1274051 bytes matches canonical pin, evidence run 33608210402, 48 physical pages. All 17 PNGs independently matched size, hash, dimensions 1324x1871 and fully decoded. Actual all 17 pages visually read via lossless paired images and single p40, printed/physical numbers agree, footer 07/2018. Raw PDF not locally rehashed.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|17|224605|3cd593a94277ac98de653b9578eaf3fcdb6b57399fcacd3135fdccefb0948939|
|18|161538|2a7dda9b8b7a9bbc4d7a1fd3eddb67a5c608bd9d5d34b6992b1f21553840779e|
|19|202290|03ff5bdefa2fa65fb0295808a1761f63a12f31d4f9f0581e606a0efe908210ea|
|20|244473|75067279efafefa68fcb73511de9aaa96d51bced329a3e743f236394b0562d4c|
|24|218380|d1647155d5a5207786eb91f9aa3cab6ae0c2791b8f58be45b183a513e6bfdc87|
|25|212571|ab7b38c41127039e40974f415071f74b56f24d7f321ace3a2c51ed63a357c2fb|
|26|226888|6f5d6e4edea2e59a65f1717348e0918faa53784fd732ee25ee32706ddc99bb4a|
|27|221196|8351cb9e29d2090214b452e086dfc57442edd03f9752934eff6a379e0c0af1d5|
|28|145546|35196477a114a3364371b8d5daff78799eb1316531d04295804cadbe9551e321|
|30|216475|30513db50a9880f987853ecdbab4d0fcafffda07ec9df09f804f021c6c94a036|
|32|201251|94e116911442f86f2799db72b3704e7a66c589f4339cf57d1024c68c908c127e|
|34|169257|582634d97abf6f3bc3c0a93e05a10b13f8389c10bd0e56966932a727a7845e75|
|36|151293|56b9ba4f2dc58a66a5e31be52d4026d7e46827fef538d1fdb8b72ac359f205a6|
|37|162337|0fde96f298f8e1008eb719a9ff267458b848df80c478fd3969d7fda670df1e20|
|38|171242|6f1877bb43ad66122bceb39a31827fc8a7b65b6b046c9c09f744634898f14f04|
|39|157228|a57307546db2b91896936c45abf87b9a098272ff15ff501ff6d34037b48f63b7|
|40|228825|5f5cef7125ad658987f259a62c0d669dce5dad7b24a9511efdaf58ddde010901|

SDS-specific cumulative ten distinct archives, 92 verified PNG entries / distinct source-page pairs, 89 actual visual views (four repeated EN service pages), 85 distinct visually inspected source-page pairs.

## Comparative body and authority

Fresh actual Common V2.1 blob 05977c9f86c7c9dd0b48f36a4a4e9be32e94659e and Enum V2.1 311464690ad60749ed8d326217787e4b8ed0b718; scoped comparative authority only. Neither selected SDS V1.0 nor SDS V2.0 includes these files. Previously verified exact selected dependency routes and 21-type normalized comparison retained. No full schema equivalence or substitution.

- p17 §§2.9/2.10 Tables9/10: two ordinary mandatory 1:1 response rows without Choice marker; actual mandatory exclusive choice, DRCOM10-002. DataAcceptedResponseData TimeStamp and DataAccepted mandatory, ErrorCode and ErrorInformation optional. Immediate Store response, no callback ACK.
- p18 §§2.11/2.12 Tables11/12 DataVersion mandatory DataType/VersionRef; list 1:* is separate from direct StoreLogMessages 0:* field. p19 §§2.15/2.16 Tables15/16 DeviceSpecification and list 1:* agree. Table15 still points to §3.3, which actual p34 Table67 describes as DataIntervalEnumeration, DeviceClass actual §3.4. Contextual cross-reference observation only. p20 Table18 status list 1:* versus XSD 0:* is CE-012, not SDS configuration list.
- p24 §2.32 Table32 MessageProvider and literal MessageBody; executable Message (CE-021). p25 §2.33 Table33 four required message members Message-ID, TimeStamp, MessageType, MessageText. No inferred ID uniqueness or log ordering. pp25–26 §2.37 Table37 outer ServiceName and Device, actual Service and Device mandatory (CE-022). p26 §2.40 Table40 explicitly distinguishes Autostart via DeviceManagement, not SystemManagement. p27 §2.42 Table42 ServiceSpecification mandatory ServiceName and IBIS-IP-Version, device context for systemwide identification; literal cf.0 existing DRCOM10-007.
- p27 §2.45 Table45 separate ServiceStart with mandatory ServiceIdentification and Autostart; p28 §2.46 Table46 ServiceStartList contains ServiceIdentification 1:* only. Exact V2.1 type declarations freshly rechecked and agree with historical V1.0 and later V2.0. No list-item substitution or inferred whole-system completeness.
- p30 §§2.54/55 Tables54/55 and p32 §§2.60/61 Tables60/61 Client-IP-Address mandatory, optional ReplyPort and PDF Reply-Path vs executable ReplyPath (CE-025), exclusive immediate Active or OperationErrorMessage. No Heartbeat or callback ACK, no inferred wire roots.
- p34 §3.4 Table68 14 exact DeviceClass values including MultiFunctionalDisplay, which is absent in selected V1.0 and V2.0. p36 §3.11 Table75 eight exact ErrorCode values, adding OperationNotSupported to seven earlier codes; not legal selected SDS V1.0/V2.0 enum value. p37 §3.18 Table82 MessageType Status/Warning/Error and p39 §3.23 Table87 filter ErrorMessage/StatusMessage/WarningMessage/All match all three exact enum files. p38 §3.21 Table85 lists 22 exact V2.1 service names including both historical management/documentation names; repeated publisher PCS-missing-in-V1.0 remark does not authorize XSD edits. Existing DR3012GC24-004 scope unchanged. p39 §3.22 Table86 starting exists in later V2.0/V2.1 but not selected V1.0, separate candidate unchanged. p40 §4.2.1 history confirms V2.0 addition of PCS/three video services, §4.2.2 readyForShutdown; history not substitution for body.
- Actual comparisons corroborate the four established Common findings without adding identities, scope promotion, aliases, XML tests, unsupported encoding, runtime matcher, callback assumptions or individual provider duties. Targeted relevant Common documentary comparison complete, not exhaustive Common deep read. Additional SDS candidates NumberOfEntries and DE LogMessageData caption remain separate evidence only.

## Next bounded step

Request historical EN V1.0 pp31–38,40–48,62–63 (19 pages), source pin e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 /2403598 bytes, evidence run37895410420. Targets actual HTTP/general operation convention body, architecture/system configuration and startup, concrete SDS provider and client roles, and DMS/logging detail context (pp62–63 navigation targets only; verify relevance after reading). Earlier SystemManagement EN presence and detail reports freshly read for navigation; no new SDS visual credit until actual pages read. Independently distinguish exactly-one service presence after completed historical base-service startup, later static-assignment exception, and individual operation duties. Specifically examine whether startup GetSystemConfiguration call, system configuration provisioning, log store/retrieve, or subscription examples impose duties by role and scope, rather than automatically copying SystemManagement decisions. Then historical DE and later Base architecture comparison using exact source pages, finish obligation assessment and integration. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes or new IDs. Full gates and checked ai-mem milestone only after accepted transfer.
