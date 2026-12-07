# Phase C — SystemDocumentationService V1.0: Common V2.0 comparative source review

2026-12-07. PHASE-C-SDS-V10-TRANSFER-21. Parent 398abaac38e8777249443ab09d78794b14a667e9; renderer 47718417224 and handoff 47718417294 SUCCESS on exact parent.

## Independent original evidence

Artifact 16016203311, 2393030 bytes, locally computed SHA256 1325213a6a30980dd1d6f2ca539a9b516f3e3e1e4d0b1e6a5145c4ee322aa399 equals GitHub metadata; ZIP CRC clean. Manifest COMMON_V2.0, official URL https://www.vdv.de/301-2-1-sds-v-2-0.pdfx, SHA256 23806f025d0412c1b5f9c2ac98ee3cd0c1c08cc97aba4f0dd2eb88c485182088 /946088 bytes matches actual canonical pin, evidence run 33279811315, 45 physical pages. All 14 PNGs independently matched size, hash, dimensions 1323x1871 and fully decoded; all 14 individually opened and visually read. Printed and physical numbers agree. Raw PDF not locally rehashed.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|16|236334|383647858a6bdb5c1826ced25954e5f0d9aa4ad9c3bc31eeb85bb8ad2daa4238|
|17|191619|4a4d9d20f5108d299bd085dc5716ce2a3decbd3bb10db6ebdcf533c49e7d83eb|
|18|168637|9dd7cce4496abaeb07f79216994e759a62df2fde3826d3860ef7e8434cb180ba|
|22|218714|7a4a8c44c8f4ee279c67bd4eecc6c9b0b19359224ecb421037b676a4baa60dbc|
|23|213248|78168fba8cefa4864fe802dddf14b6d46ab5dd30369bdff169dad50badcb6bec|
|24|227829|d550a92483fa50c62c9a6efa35436f3293c96e92459dfee53d615acec3635d4a|
|25|220286|e4b8d430df720dcd02243f8ad3388ac51518a4a9b34d3b49dca76d16d20ce754|
|28|217331|4720fc1565b899b093d8b8a21cb01306c49f53e34a60fbe8ff193a22ab08d258|
|30|201791|7401106ab319533b8975036779aa9230fab98deb73838a1a3786fbb5c7fc70d1|
|32|167166|3414f9c56cc66d74f2c1fd522d35879fb873cbf29d56fba2aec699cab01878c8|
|34|148532|d9cbe2dbed19659e5f4e1e450f105d4611f968278381d47cd7d42d47421bd3b2|
|35|159486|5b4579848b147395460d25d5b4e39a8ba4307246f4a174f48ca53439cd655a31|
|36|180414|6d77711683f059cdbe5e3a8fdf322560b10e3ae056b79b547671bc45c9f58a16|
|37|127838|68ab2e55852f3841450da3d3a2dc6065dcf61f7878c4504618b54dacc96d19f8|

SDS-specific cumulative eight distinct archives, 74 verified PNG entries / distinct source-page pairs, 71 actual visual views including four repeated EN service pages, 67 distinct visually inspected source-page pairs.

## Actual comparative body and exact authority

Fresh read of Common V2.0 8608e3dcd665c197c34da7f6ec6af5a3758da164, Enum V2.0 27e3c183b00381d959622d13c10543123af8eef6 and historical selected Common V1.0 194f73adfb9a62dfff8ce6a7b6a0cdc9b1c6a36c. V2.0 is selected only for separate later SDS V2.0 service profile, never substitution into historical V1.0. Earlier full scoped 21-type normalized comparison remains controlling; current exact bodies freshly checked for key response, log, service identification, subscription and ServiceStart types.

- p16 §§2.9/2.10 Tables9/10: DataAcceptedResponse again ordinary two 1:1 rows, not marked Choice. Actual XSD mandatory exclusive xs:choice, existing DRCOM10-002. DataAcceptedResponseData TimeStamp and DataAccepted mandatory, ErrorCode and ErrorInformation optional. Immediate Store response, no callback ACK inference.
- pp16–17 §2.11 Table11 DataVersion DataType and VersionRef mandatory. §2.12 Table12 DataVersionList 1:* is separate from direct StoreLogMessages 0:* field. p18 §§2.15/2.16 Tables15/16 DeviceSpecification and configuration list 1:* agree. Table15 still refers to 3.3, which actual p32 Table67 identifies as DataIntervalEnumeration; DeviceClass actual §3.4 Table68. Record exact wrong cross-reference as contextual observation, no new ID or runtime rule. Status-list Table18 1:* vs actual 0:* (existing CE-012), not SDS configuration list.
- p22 §2.32 Table32 LogMessage MessageProvider and literal MessageBody mandatory; selected V1.0 and later V2.0 both Message, CE-021. p23 §2.33 Table33 Message-ID, TimeStamp, MessageType, MessageText mandatory. No inferred ID uniqueness or log ordering.
- pp23–24 §2.37 Table37 outer ServiceName and Device, selected actual Service and Device mandatory; CE-022. p25 §2.42 Table42 ServiceSpecification device-local name/version and system identification needs Device; literal cf.0 existing DRCOM10-007. p24 §2.40 Table40 distinguishes Autostart via DeviceManagement. p25 §2.45 Table45 now documents separate ServiceStart with mandatory ServiceIdentification and Autostart. Both selected V1.0 and later V2.0 XSDs define this separate type, but ServiceStartListStructure contains only ServiceIdentification 1:*, not ServiceStartStructure. **The following documentary list table is not in this render.** Do not infer its contents or claim agreement until p26 checked. No new finding or scope change. Targeted actual frozen semantic registry search for ServiceStartList/ServiceStartStructure returned no specific hit, not exhaustive identity proof.
- p28 §§2.54/2.55 Tables54/55 and p30 §§2.60/2.61 Tables60/61: mandatory Client-IP-Address, optional ReplyPort, PDF Reply-Path vs actual ReplyPath (CE-025). Both immediate exclusive Active or OperationErrorMessage; no Heartbeat or callback ACK. No implicit root adapter.
- p32 §3.4 Table68 all 13 DeviceClass values exact later V2.0 (same as historical V1.0). p34 §3.11 Table75 seven ErrorCode values exact later V2.0 (same as historical V1.0); OperationNotSupported not present. p35 §3.18 Table82 MessageTypeEnumeration Status, Warning, Error; p37 §3.23 Table87 SystemDocumentationInformationEnumeration ErrorMessage, StatusMessage, WarningMessage, All: exact sets in both XSD versions. p36 §3.21 Table85 lists 16 service names matching V2.0; four additions over selected V1.0: PassengerCountingService, VideoLiveService, VideoRecordingService, VideoDisplayService. Publisher remark acknowledges missing PCS in V1.0 and suggests manual addition, not authority to change selected normative XSD; existing DR3012GC24-004 scope unchanged. Table86 lists starting (later V2.0 actual enum includes it, prior verified), historical V1.0 lacks it; prior candidate remains separate, not message type or filter. No new XSD-instance test or provider duty.

## Next bounded step

Request COMMON_V2.0 p26 to fill the missing ServiceStartList continuation after §2.45; page location is a navigation hypothesis until visual reading. Then targeted COMMON_V2.1 (pin a6a22ce5670df81302ed2c54e661abc87e1314449f9bc22d41eae437839aed32 /1274051 bytes) relevant comparative structures including both ServiceStart and actual list, and independent startup/general duties. Six operation rows remain evidence-only; one documented SystemConfiguration family. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes or new IDs. Full gates and checked ai-mem milestone only after accepted transfer.
