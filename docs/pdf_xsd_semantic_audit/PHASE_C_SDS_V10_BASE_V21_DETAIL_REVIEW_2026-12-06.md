# Phase C — SystemDocumentationService V1.0: independent Base V2.1 comparison and publication boundary

2026-12-06. PHASE-C-SDS-V10-TRANSFER-21. Parent c47e0fb462fbfc7e010e3f1df1db00537d62c7dd; renderer 47706119775 and handoff 47706119778 SUCCESS on exact parent.

## Original page verification

Artifact 16011351979, 1563596 bytes, locally computed SHA256 78160f3023ac568ce8158b0150c0bcafe4f1eb2d88425daf3a48a40c85e98dab equals GitHub metadata; ZIP CRC clean. Manifest VDV301-2_BASE_V2.1, official URL https://www.vdv.de/301-2-sds-v2-1-basicservices.pdfx, source SHA256 685fdca55dbb4f525390bad6bdbb00700be78a408dc4c2fa770b094edf4afe0a /2671005 bytes, canonical pin run 33752224704, 130 physical pages. All eight PNGs independently matched size, hash, dimensions 1324x1871 and fully decoded; all eight individually visually inspected from fresh exact archive entries. Printed/physical page numbers agree. Raw PDF not locally rehashed.

|Page|Bytes|PNG SHA256|
|---|---:|---|
|111|193681|e6b0f8eec39f12b244b676a1ed74ca92a641ce551a9596b570799cfba7a31426|
|112|224910|81aafe63728781c934231f4f6d30dccfac2336ec38f9e508079b09bb443c5fc2|
|113|231631|80313ef762b6a47d606cadf2049bef5d4719446d4e0638eec592e033103d96ea|
|114|218809|024328c0bec86770aae3c3f9a30150902e65920e62860b3521b366f75766040f|
|115|240460|0eb9829d55189ab4b83ad903f1f45d2139bacf3ef11d41f103360bf822de48ee|
|116|179451|57e9e69411b7267cd9422aa5305c4e86b79a51b472c062a13bd463df1bc45d72|
|117|229052|1a7c92e33ae01a04de621fa8a123941a478923dc020dc1dde532e6e80ad75db0|
|118|206869|4e69698cca2b9ce9874e60c00d3ffc533d8ba6b16f098711306c2498f26ec79f|

SDS-specific cumulative four distinct archives, 21 distinct verified PNG entries and source pages, 25 archive-backed visual page views (four repeated EN pages). Surrounding p111 DMS update and pp115–117 SystemManagement are boundary/context, not SDS operation duties.

## Exact later schema route

Actual working and official VDVde/VDV301 tag VDV-301-2.1 file contents and Git blob identities match all three selected later V2.0 files, independently of prior VDV-301-2.0 fetch:
- IBIS-IP_SystemDocumentationService_V2.0.xsd ab959dddbfa2b8ca420af1b079501f94cff38051
- IBIS-IP_common_V2.0.xsd 8608e3dcd665c197c34da7f6ec6af5a3758da164
- IBIS-IP_Enumerations_V2.0.xsd 27e3c183b00381d959622d13c10543123af8eef6

No automatic replacement with Common/Enum V2.1 merely because publication or release tag is V2.1. Historical SDS V1.0 closure remains separate. No new XML instance execution.

## Visible Base V2.1 service body

p112 §7.2 bilingual introduction: correct heading, German prose SystemDocumenationService (existing DR3012V20-004); English prose SystemDocumentationService spelled correctly. Both main tasks and automatic configured host start described, HTTP. p112 §7.2.1 Table53 six unmarked rows, all operation names and request/response types agree with EN Table102, DE Table23, Base2.0 Table28. Actual detail locators:
|Operation|Actual locator|
|---|---|
|GetSystemConfiguration|p113 §7.2.2 Tables54–55|
|SubscribeSystemConfiguration|p113 §7.2.3|
|UnsubscribeSystemConfiguration|p113 §7.2.4|
|StoreSystemConfiguration|pp113–114 §7.2.5 Table56 and §7.2.5.2 p114|
|StoreLogMessages|p114 §7.2.6 Table57 and §7.2.6.2|
|RetrieveLogMessages|p114 §7.2.7 Tables58–60|

Get has no request structure; response Choice SystemConfiguration or OperationErrorMessage. Table55 mandatory timestamp and lists, optional literal HertbeatIntervall xs:duration. Table56 mandatory lists without timestamp and same optional typo/type. Actual XSD V2.0 HeartbeatInterval IBIS-IP.duration both, V1.0 HeartbeatIntervall double/duration. Interval describes cyclic SystemManagement request, not subscription heartbeat. p113 list refs now VDV301-2-1 instead of Base2.0 broken references; generic Common citation not explicit edition. p114 both Store immediate responses refer to general information-transfer acknowledgement; Table53 directly names DataAcceptedResponseStructure, not callback ACK. Table57 0:* LogMessage and DataVersion, no inferred nonempty rule. Table58 mandatory InformationType and NumberOfEntries xs:int; actual V2.0 wrapper IBIS-IP.int with Value xs:int and optional ErrorCode. Table59 exclusive LogMessageData or OperationErrorMessage. Table60 actual correct LogMessageData header and caption, required TimeStamp and 1:* Message. No retention, ordering, count-range, zero-result, unsupported representation or callback inference.

p118 §8.1 Version2.0, §8.1.1 no functional upgrade; §8.1.2 claims spelling change HeartbeatIntervall to HeartbeatInterval in two structures. Actual p113 tables still HertbeatIntervall. Existing DR3012-003 and linked DR3012V20-003 retain exact executable distinction and no double-report; history not substitute for body. §8.1.3 explicitly states relocation of Common structures/enums into VDV301-2-1 and addition of best-practice notes §§2.1.1 and 5.2. This corroborates earlier static assignment comparison but does not independently establish a universal provider minimum. p115 §7.3 SystemManagement may connect only to one SDS IBIS-IP version; no parallel Management; this is not universal prohibition on every SDS instance. p111 DMS FinalizeUpdate/FinalizeAllPendingUpdates duties not SDS duties. pp116–117 contain SystemManagement operations, no additional SDS operation.

## Four-publication comparison complete, candidates kept separate

- NumberOfEntries: DE V1.0 p66 Table28 IBIS-IP.int agrees with historical selected XSD; EN p89 Table107 xs:int; Base2.0 p101 Table33 xs:int; Base2.1 p114 Table58 xs:int. Exact selected V1.0 and later V2.0 both IBIS-IP.int wrapper; literal type discrepancy persists across checked EN/later editions, not DE V1.0. No new identity or XML rule, independent Common body and later scope still to review before any separate finding admission.
- LogMessageData caption: DE V1.0 p66 Table30 wrong SystemConfigurationData; EN p89 Table109, Base2.0 p101 Table35, Base2.1 p114 Table60 actual correct LogMessageData. Only DE V1.0 among four checked publications, not universal chronology claim; EN published earlier. No aliases, new finding IDs or matcher.
- Six operation names and role type mappings unchanged across four, none explicitly optional. One documented SystemConfiguration triplet only. Individual provider support duties not yet classified. Existing DR3012V20-004 scope unchanged; exact language distinctions preserved.

## Next bounded step

Request historical EN V1.0 embedded Common pp95–109,117–118, source pin e3bbfa9236fbbf5cddcf18bbcfd753b2c01516436e37d9b7d96a5b7c23cf80a7 /2403598 bytes. Page ranges are navigation targets, not confirmed section locators until visible review. Target actual §§10.9,10.11,10.16,10.32–33,10.45,10.51–52,10.57–58, enum and wrapper as available; request missing pages separately if necessary. Previous SystemManagement EN Common report available for navigation only, no new SDS visual credit until actual pages opened. Then selected Common V1.0 original, later documentary comparisons as relevant, historical architecture/startup and general conventions/roles, independent duty assessment. Accepted 11/39,229/195/161/68,49 groups,192 IDs,0 automatic probes unchanged. No XSD/catalog/registry/runtime changes or new XML instance execution. Full gates and terminal handoff/ai-mem only after transfer.
