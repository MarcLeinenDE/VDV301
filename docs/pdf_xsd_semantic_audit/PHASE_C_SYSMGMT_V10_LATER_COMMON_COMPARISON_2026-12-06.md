# Phase C — SystemManagementService V1.0: Common V2.0 and partial V2.1 documentary comparison

2026-12-06. PHASE-C-SYSMGMT-V10-TRANSFER-20. Parent fb7f50a61f11d861f53801cef330715f6475b3b6, handoff 47666495993 SUCCESS and pinned COMMON_V2.0 renderer 47666495975 SUCCESS. All comparison publications remain independent of exact selected V1.0 dependency closure. No canonical catalog transfer.

## Verified artifacts

New Common V2.0 archive 15994708394, 2431861 bytes SHA256 3043322348529eb6be9ba28f8c18578d01f231ec2fa833b1caf5fd3671f3ae14. Exact source COMMON_V2.0, SHA256 23806f025d0412c1b5f9c2ac98ee3cd0c1c08cc97aba4f0dd2eb88c485182088 / 946088 bytes. Local digest/size match fresh GitHub metadata, CRC PASS, 15 manifest PNGs (17–18,23–25,28,30,32–39) all matched hash, size, decoded dimensions and loaded successfully.
Actually visibly read 11 pages with source footer 02/2018:
- p18 9dd7cce4496abaeb07f79216994e759a62df2fde3826d3860ef7e8434cb180ba
- p23 78168fba8cefa4864fe802dddf14b6d46ab5dd30369bdff169dad50badcb6bec
- p24 d550a92483fa50c62c9a6efa35436f3293c96e92459dfee53d615acec3635d4a
- p25 e4b8d430df720dcd02243f8ad3388ac51518a4a9b34d3b49dca76d16d20ce754
- p28 4720fc1565b899b093d8b8a21cb01306c49f53e34a60fbe8ff193a22ab08d258
- p30 7401106ab319533b8975036779aa9230fab98deb73838a1a3786fbb5c7fc70d1
- p32 3414f9c56cc66d74f2c1fd522d35879fb873cbf29d56fba2aec699cab01878c8
- p33 2f8b91dd5121b2c0d0e9542432eaab8fd560276f781929ecbc621d9eb32ae70a
- p34 d9cbe2dbed19659e5f4e1e450f105d4611f968278381d47cd7d42d47421bd3b2
- p36 6d77711683f059cdbe5e3a8fdf322560b10e3ae056b79b547671bc45c9f58a16
- p37 68ab2e55852f3841450da3d3a2dc6065dcf61f7878c4504618b54dacc96d19f8
Other pages verified technically only.

Reused locally existing exact Common V2.1 archives 13230290899 (run41634518610, 513378 bytes SHA256 727499dc466a2070a540316816fb7080cfdccdebc9bcafeb8f57ee91ba6713af, 3 PNGs) and 15935163567 (run47526200271, 1550693 bytes SHA256 b8f9247a17071308de2a76d039a16b6955364d191040b4369b00753faf7bf70e, 9 PNGs). Local sizes/digests compared against previous exact archive metadata, CRC clean, all 12 PNGs hash/size/decoded dimensions verified, pin COMMON_V2.1 a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32 /1274051 bytes. Fresh visible 07/2018 pages p20 75067279efafefa68fcb73511de9aaa96d51bced329a3e743f236394b0562d4c, p30 30513db50a9880f987853ecdbab4d0fcafffda07ec9df09f804f021c6c94a036, p32 94e116911442f86f2799db72b3704e7a66c589f4339cf57d1024c68c908c127e, p35 6c50d20bc2d2dfa823a15991fb378563711ad5287b3676100e723ab22649c09b, p36 56b9ba4f2dc58a66a5e31be52d4026d7e46827fef538d1fdb8b72ac359f205a6. Others technical check only. No raw PDF locally rehashed.

Cumulative preparation counts per previous reports: 22 distinct render archives, 154 PNG entries, 70 visible page views (69 distinct source/page pairs, EN p47 repeat). No new CI count implied for reused archives.

## V2.0 actual source comparison

p18 §2.15 Table15 DeviceSpecification requires DeviceClass/DeviceID, §2.17 Table17 DeviceSpecificationWithState requires identity/state, §2.18 Table18 DeviceSpecificationWithStateList documents item 1:* (exact selected V1.0 and separate V2.0 both 0:*). p23 §2.37 ServiceIdentification text explicitly includes device context unlike ServiceSpecification (cf.2.42). p24 Table37 same outer ServiceName vs executable Service; §2.38 Table38 ServiceIdentificationWithState mandatory identification/state, §2.39 Table39 item 1:* and ServiceSpecificationWithState type vs executable identification type and 0:*. p25 §2.42 Table42 ServiceSpecification ServiceName and IBIS-IP-Version required, explicit system-wide Device context; §2.43/44 Tables43/44 device-local counterpart. Existing CE-012, CE-018, CE-019, CE-022 retained; no runtime changes. p28 §§2.54/55 Tables54/55, p30 §§2.60/61 Tables60/61 generic Subscribe/Unsubscribe exact shared request shapes (PDF Reply-Path vs XSD ReplyPath, CE-025) and exclusive Active/error choice; no Heartbeat or callback ACK. p32 §3.4 Table68 DeviceClassEnumeration 13 values; p33 §3.5 Table69 adds readyForShutdown vs V1.0. p34 §3.11 Table75 seven ErrorCode values, no OperationNotSupported. p36 §3.21 Table85 ServiceNameEnumeration lists 16 values, including PassengerCountingService and three video services; §3.22 Table86 ServiceStateEnumeration lists defective/notrunning/running/starting/standby. All these enumeration sets match exact separate Enum V2.0 as verified in preceding report, not selected V1.0.

**Explicit historical publisher remark:** p36 immediately after Table85 states that PassengerCountingService is missing in V1.0 ServiceNameEnumeration and suggests manually adding the entry if needed. This is direct publisher documentation of the missing enum, corroborates the boundary recorded in DR3012GC24-004 (glossary defect and missing-enum context), not permission under our audit contract to alter authoritative released bytes. No local repair, alias, implicit alternative dependency, runtime mapping or new Finding ID. Any future manufacturer-specific modified schema would require separate explicit authorization and provenance, not relabelled official. No expansion of unrelated finding scope. This remark is distinct from starting: no explicit starting-specific repair instruction seen on p36. V2.0 Table86 and exact V2.0 enum establish a corrected value set relative to earlier V1.0 candidate observation, not proof of complete historical issue boundary or cause; independent future review must inspect DE2016 enum body, exact original release contexts, and appropriate executable positive/negative samples. No new XML test in this checkpoint.

## V2.1 partial actual source comparison

p20 §2.18 Table18 still 1:* vs actual exact V2.1 (and selected V1.0) 0:*; p30 §§2.54/55 Tables54/55, p32 §§2.60/61 Tables60/61 unchanged shared request and exclusive immediate responses, no heartbeat. p35 §3.5 Table69 four states including readyForShutdown. p36 §3.11 Table75 additionally OperationNotSupported; valid in exact V2.1 Enum but not selected V1.0. Need actual missing body p19 device specification and state, p25–27 systemwide/device-local service identity and list types, p34 DeviceClass, p38–40 actual ServiceName/ServiceState tables and remark; request these as navigation targets. No assertion of new V2.1 document evidence for missing pages yet.

Next: finish Common V2.1 missing pages, compare exact document/XSD enum boundary and explicit publisher note if repeated. Then historical Base V2.0/V2.1 startup/system-presence and general-convention evidence using exact visible original pages and prior validated references. Determine source-specific exactly-one running legacy system presence separately from six individual duties and two conditional families. Implement independent module/catalog/shared-model transfer only after completed duty source review. No new findings, aliases, XSD changes, probes or runtime implementation. Counts unchanged 10/39,223/189/161/62,47 groups,192 IDs. Full gates, terminal handoff and ai-mem after accepted milestone.
