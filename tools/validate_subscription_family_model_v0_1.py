#!/usr/bin/env python3
"""Catalog-wide subscription family audit gate; synthetic fixtures only.

No actual evidence ingestion, provider applicability decision, live requests,
manufacturer verdict, or XSD override. Legacy row conditions remain traceable;
the catalog group model distinguishes direct clauses and conditional closure.
"""
from __future__ import annotations

import copy
from itertools import product
import json
from pathlib import Path
from validate_service_operation_obligations_sds_v10_v0_1 import CONDITION as SDS10_CONDITION
from validate_service_operation_obligations_sds_v20_v0_1 import CONDITION as SDS20_CONDITION

from validate_service_operation_obligations_tsm_v21_v0_1 import FACTS as TSM_FACTS, fixture_context as tsm_fixture_context
from validate_service_operation_obligations_tsm_v22_v0_1 import FACTS as TSM22_FACTS, fixture_context as tsm22_fixture_context

from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError

ROOT = Path(__file__).resolve().parents[1]
MODEL = "sdk_manifest/subscription_family_model_v0.1.json"
SCHEMA = "sdk_manifest/subscription_family_model_v0.1.schema.json"
VALIDATOR = "tools/validate_subscription_family_model_v0_1.py"
POINTER = dict(manifest=MODEL, schema=SCHEMA, validator=VALIDATOR,
               semantics="canonical_group_model_legacy_conditions_retained_for_provenance")
VERBS = ("Get", "Subscribe", "Unsubscribe")
FIELDS = ("provider", "profile", "service", "family", "role", "operation")
ROLE = "client_request_provider_immediate_response"
BASE = ("DeviceInformation", "DeviceConfiguration", "DeviceStatus",
        "DeviceErrorMessages", "ServiceInformation", "ServiceStatus")
ADDED = ("AllSubdeviceInformation", "DeviceStatusInformation",
         "AllSubdeviceStatusInformation", "AllSubdeviceErrorMessages")
NEW = tuple(f for f in BASE if f != "DeviceConfiguration") + ADDED
INTEGRATION = ("DeviceInformation", "AllSubdeviceInformation", "DeviceStatus",
               "DeviceStatusInformation", "AllSubdeviceStatusInformation",
               "DeviceErrorMessages", "AllSubdeviceErrorMessages",
               "ServiceInformation", "ServiceStatus")
DMS = "xsd:DeviceManagementService@"
SMS = "xsd:SystemMonitoringService@2.2:official"
DOOR = "xsd:DoorStateService@2.1:official"
PCS = "xsd:PassengerCountingService@2.1:official"
PCS10 = "xsd:PassengerCountingService@1.0:official"
SYSMGMT = "xsd:SystemManagementService@1.0:official"
SDS10 = "xsd:SystemDocumentationService@1.0:official"
SDS20 = "xsd:SystemDocumentationService@2.0:official"
CIS10 = "xsd:CustomerInformationService@1.0:official"
CIS20 = "xsd:CustomerInformationService@2.0:official"
CIS22 = "xsd:CustomerInformationService@2.2:official"
CIS23 = "xsd:CustomerInformationService@2.3:official"
CIS24 = "xsd:CustomerInformationService@2.4:candidate"
JIS10 = "xsd:JourneyInformationService@1.0:official"
BLS10 = "xsd:BeaconLocationService@1.0:official"
DLS10 = "xsd:DistanceLocationService@1.0:official"
GNSS10 = "xsd:GNSSLocationService@1.0:official"
NLS10 = "xsd:NetworkLocationService@1.0:official"
TKT10 = "xsd:TicketingService@1.0:official"
TVS21 = "xsd:TicketValidationService@2.1:official"
TVS22 = "xsd:TicketValidationService@2.2:official"
TSI21 = "xsd:TrainSetInformationService@2.1:official"
TSI22 = "xsd:TrainSetInformationService@2.2:official"
TSM21 = "xsd:TrainSetManagementService@2.1:official"
TSM22 = "xsd:TrainSetManagementService@2.2:official"
VDS20 = "xsd:VideoDisplayService@2.0:official"
VLS20 = "xsd:VideoLiveService@2.0:official"
VRS20 = "xsd:VideoRecordingService@2.0:official"
VRS24 = "xsd:VideoRecordingService@2.4:candidate"
ARA24 = "xsd:AnalogRadioService@2.4:candidate"
EXPECTED = {
    DMS+"1.0:official": BASE, DMS+"2.0:official": BASE,
    DMS+"2.1:official": BASE+ADDED, DMS+"2.2:official": NEW,
    DMS+"2.3:integration": INTEGRATION, DMS+"2.4:candidate": NEW,
    SMS: ("DeviceStatus", "ServiceStatus"),
    DOOR: ("DoorOpenStates", "DoorOperationStates"),
    PCS: ("AllData", "CountingState"),
    PCS10: ("AllData",),
    SYSMGMT: ("DeviceStatus", "ServiceStatus"),
    SDS10: ("SystemConfiguration",),
    SDS20: ("SystemConfiguration",),
    CIS10: ("AllData", "CurrentAnnouncement", "CurrentConnectionInformation", "CurrentDisplayContent", "CurrentStopPoint", "CurrentStopIndex", "TripData", "VehicleData"),
    CIS20: ("AllData", "CurrentAnnouncement", "CurrentConnectionInformation", "CurrentDisplayContent", "CurrentStopPoint", "CurrentStopIndex", "TripData", "VehicleData"),
    CIS22: ("AllData", "CurrentAnnouncement", "CurrentConnectionInformation", "CurrentDisplayContent", "CurrentStopPoint", "CurrentStopIndex", "TripData", "VehicleData"),
    CIS23: ("AllData", "CurrentAnnouncement", "CurrentConnectionInformation", "CurrentDisplayContent", "CurrentStopPoint", "CurrentStopIndex", "TripData", "VehicleData"),
    CIS24: ("AllData", "CurrentAnnouncement", "CurrentConnectionInformation", "CurrentDisplayContent", "CurrentStopPoint", "CurrentStopIndex", "TripData", "VehicleData"),
    JIS10: ("AllData", "CurrentBlockRef"),
    BLS10: ("Data",),
    DLS10: (),
    GNSS10: (),
    NLS10: (),
    TKT10: ("CurrentTariffInformation", "ValidationResult"),
    TVS21: ("CurrentStopPoint", "Razzia", "CurrentLine", "VehicleData"),
    TVS22: ("CurrentTariffStop", "Razzia", "CurrentLine", "VehicleData"),
    TSI21: ("TrainSetComposition",),
    TSI22: ("TrainSetComposition",),
    TSM21: ("TrainSetComposition",),
    TSM22: ("TrainSetComposition",),
    VDS20: ("DisplayState",),
    VLS20: (),
    VRS20: ("VideoRecordingState",),
    VRS24: ("VideoRecordingState",),
    ARA24: (),
}
UNPAIRED = {
    DMS+"2.1:official": {"GetUpdateHistory": "CONDITIONAL"},
    DMS+"2.2:official": {"GetDeviceConfiguration": "UNRESOLVED", "GetUpdateHistory": "OPTIONAL"},
    DMS+"2.3:integration": {"GetDeviceConfiguration": "UNRESOLVED", "GetUpdateHistory": "UNRESOLVED"},
    DMS+"2.4:candidate": {"GetDeviceConfiguration": "UNRESOLVED", "GetUpdateHistory": "OPTIONAL"},
}
CORE_OLD = set(BASE) - {"DeviceErrorMessages"}
CORE_NEW = {"DeviceInformation", "DeviceStatus", "ServiceStatus"}
CONVENTION = {
    DMS+"1.0:official": [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36])],
    DMS+"2.0:official": [("VDV301-2_BASE_V2.0", [52])],
    DMS+"2.1:official": [("VDV301-2_BASE_V2.1", [53])],
    DMS+"2.2:official": [("VDV301-2_GC_V2.2", [40]), ("VDV301-2_GC_V2.2", [48,49])],
    DMS+"2.4:candidate": [("VDV301-2_GC_V2.4", [44]), ("VDV301-2_GC_V2.4", [52,53])],
    SMS: [("VDV301-2_GC_V2.2", [40]), ("VDV301-2_GC_V2.2", [48,49])],
    DOOR: [("VDV301-2_BASE_V2.1", [53])],
    PCS: [("VDV301-2_BASE_V2.1", [53])],
    PCS10: [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36])],
    SYSMGMT: [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36])],
    SDS10: [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36])],
    SDS20: [("VDV301-2_BASE_V2.0", [52]), ("VDV301-2_BASE_V2.1", [53])],
    CIS10: [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36])],
    CIS20: [("VDV301-2_BASE_V2.0", [52]), ("VDV301-2_BASE_V2.1", [53])],
    CIS22: [("VDV301-2_GC_V2.2", [40]), ("VDV301-2_GC_V2.2", [48,49])],
    CIS23: [("VDV301-2_GC_V2.3", [40]), ("VDV301-2_GC_V2.3", [48,49])],
    JIS10: [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36])],
    BLS10: [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36])],
    TKT10: [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36])],
    TVS21: [("VDV301-2_BASE_V2.0", [52]), ("VDV301-2_BASE_V2.1", [53])],
    TVS22: [("VDV301-2_BASE_V2.0", [52]), ("VDV301-2_GC_V2.2", [40]), ("VDV301-2_GC_V2.2", [48,49])],
    TSI21: [("VDV301-2_BASE_V2.0", [52,53])],
    TSI22: [("VDV301-2_BASE_V2.0", [52]), ("VDV301-2_GC_V2.2", [40,48,49])],
    TSM21: [("VDV301-2_BASE_V2.0", [52,53])],
    TSM22: [("VDV301-2_BASE_V2.0", [52,53]), ("VDV301-2_GC_V2.2", [40,48,49])],
    VDS20: [("VDV301-2_V1.0_DE", [35,36]), ("VDV301-2_V1.0_EN", [36]), ("VDV301-2_BASE_V2.0", [52,53])],
    VRS20: [("VDV301-2_V1.0_DE", [35]), ("VDV301-2_V1.0_EN", [36]), ("VDV301-2_BASE_V2.0", [52,53])],
    VRS24: [("VDV301-2_V1.0_DE", [35]), ("VDV301-2_V1.0_EN", [36]), ("VDV301-2_BASE_V2.0", [52,53])],
    ARA24: [("VDV301-2_GC_V2.3", [35,36,44,45]), ("VDV301-2_GC_V2.3", [40,48,49])],
}
CLAUSES = [
    {"trigger":"Get","required_any":["Subscribe","Unsubscribe"]},
    {"trigger":"Subscribe","required_all":["Get","Unsubscribe"]},
    {"trigger":"Unsubscribe","required_all":["Get","Subscribe"]},
]
POLICY = {
    "direct_clauses_are_documented_operation_existence": True,
    "provider_support_application": "conditional_audit_inference_requires_independent_applicability",
    "default_provider_applicability": "UNRESOLVED",
    "legacy_group_conditions": "historical_inferences_not_standalone_group_evaluation",
    "closure_does_not_create_support_observation": True,
    "independent_baseline_preserved": True,
    "all_false_is_not_overall_compliance": True,
    "unknown_or_conflict_is_not_non_support": True,
    "manufacturer_verdict_allowed": False,
    "automatic_probe_allowed": False,
    "callback_ack_inferred": False,
    "xsd_override_allowed": False,
}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def verify_model(model, profiles, pins, schema):
    Draft202012Validator(schema).validate(model)
    require(model["policy"] == POLICY and model["direct_clauses"] == CLAUSES, "exact rule and safety semantics")
    require(model["conditional_closure"] == "all_three_equal_if_all_three_clauses_apply_to_same_provider_support", "conditional closure only")
    require(model["evidence_scope"] == list(FIELDS), "exact scope dimensions")
    require([p["profile_id"] for p in profiles] == list(EXPECTED), "exact source profile list")
    require([p["profile_id"] for p in model["profiles"]] == list(EXPECTED), "exact model profile list")

    def locator(loc):
        require(loc is not None and loc["source_id"] in pins, "registered original locator")
        require(loc["sha256"] == pins[loc["source_id"]]["expected_sha256"], "exact source pin")

    for m, p in zip(model["profiles"], profiles):
        pid = p["profile_id"]
        rows = {r["operation"]:r for r in p["operations"]}
        require(len(rows) == len(p["operations"]), "unique operation keys")
        require(m["service"] == p["service"] and m["xsd_authority"] == p["xsd_authority"], "no authority/service relabel")
        if pid in (DLS10, GNSS10, NLS10):
            # Documented UDP absence of addressed operations is not an authority gap.
            inv, datagram = p["operation_inventory_review"], p["udp_datagram"]
            require(p["inventory_state"]=="inventory_verified" and not rows and p["xsd_authority"]=="official", pid+" verified zero addressed operations")
            require(inv["state"]=="DOCUMENTED_NO_ADDRESSED_OPERATIONS" and inv["subscription_family_applicability"]=="NOT_APPLICABLE_DOCUMENTED_UDP" and inv["authority_gap"] is False and inv["http_operations_applicable"] is False, pid+" documented UDP boundary")
            require(datagram["transport"]=="UDP" and datagram["delivery"]=="cyclic_multicast" and datagram["consumer_behavior"]["join_is_ibis_ip_subscription"] is False, pid+" group membership not IBIS-IP subscription")
            require(m["scope_state"]=="NOT_APPLICABLE_DOCUMENTED_UDP" and m["groups"]==m["excluded_structural_families"]==m["unpaired_gets"]==[], pid+" no group, exclusion or unpaired Get credit")
            locs = datagram["provider_behavior"]["evidence"]
            require(m["convention_evidence"]==locs and [(l["source_id"],l["printed_pages"]) for l in locs]==[("VDV301-2_V1.0_DE",[36]),("VDV301-2_V1.0_EN",[37])], pid+" exact bilingual UDP convention evidence")
            for l in locs: locator(l)
            continue
        if pid == ARA24:
            require(p["inventory_state"]=="inventory_verified" and p["xsd_authority"]=="candidate"
                    and list(rows)==["SendTelegram"], "exact ARA addressed inventory")
            row=rows["SendTelegram"]
            require(row["transport_method"]=="POST" and row["request_schema_ref"] is not None
                    and row["immediate_response_schema_ref"] is None and row["response_context"] is None
                    and row["invocation_effect"]=="external_transmission" and row["obligation"]=="UNRESOLVED"
                    and row["condition"] is None and not row["automatic_probe_allowed"]
                    and row["normative_review"]["group_application"]=="not_subscription_family_member",
                    "ARA no family, duty, response or probe promotion")
            require(m["scope_state"]=="NOT_APPLICABLE_DOCUMENTED_NON_FAMILY"
                    and m["groups"]==m["excluded_structural_families"]==m["unpaired_gets"]==[],
                    "ARA documented HTTP non-family partition")
            locs=[l for l in row["obligation_evidence"] if l["source_id"]=="VDV301-2_GC_V2.3"
                  and l["section"] in ("4.1.1","4.1.3")]
            require(m["convention_evidence"]==locs and [(l["source_id"],l["printed_pages"]) for l in locs]==CONVENTION[pid],
                    "exact ARA HTTP and family convention evidence")
            for l in locs: locator(l)
            continue
        if pid == VLS20:
            # A documented HTTP List is not a Get-family peer, a UDP-only
            # profile or an unresolved schema-authority lane.
            require(p["inventory_state"]=="inventory_verified" and p["xsd_authority"]=="official"
                    and list(rows)==["ListAllLiveStreams"], "exact VLS addressed inventory")
            row=rows["ListAllLiveStreams"]
            require(row["transport_method"]=="GET" and row["request_schema_ref"] is None
                    and row["invocation_effect"]=="read_only" and row["obligation"]=="UNRESOLVED"
                    and row["condition"] is None and not row["automatic_probe_allowed"]
                    and row["normative_review"]["group_application"]=="not_subscription_family_member",
                    "VLS no family, duty or probe promotion")
            require(m["scope_state"]=="NOT_APPLICABLE_DOCUMENTED_NON_FAMILY"
                    and m["groups"]==m["excluded_structural_families"]==m["unpaired_gets"]==[],
                    "VLS documented non-family partition")
            locs=[l for l in row["obligation_evidence"] if l["section"] in
                  ("6.1.3–6.1.4","4.1.3–4.1.4","6.1.2.1.6","4.1.2.1.6")]
            require(m["convention_evidence"]==locs and [(l["source_id"],l["printed_pages"]) for l in locs]==
                    [("VDV301-2_V1.0_EN",[35]),("VDV301-2_BASE_V2.0",[48]),
                     ("VDV301-2_V1.0_EN",[36]),("VDV301-2_BASE_V2.0",[52])],
                    "exact VLS List and family convention evidence")
            for l in locs: locator(l)
            continue
        if pid == CIS24:
            # Candidate has only structural Get/Retrieve rows, not documented triplets.
            families = list(EXPECTED[pid])
            require(list(rows) == ["Get"+f for f in families]+["RetrievePartialStopSequence"], "exact CIS V2.4 structural rows")
            require(p["inventory_state"]=="structural_inventory_verified" and p["document_source_ids"]==[], "CIS V2.4 documentary gap")
            require(m["scope_state"]=="UNRESOLVED_AUTHORITY" and m["groups"]==[] and m["convention_evidence"]==[] and m["unpaired_gets"]==[] and m["excluded_structural_families"]==families, "CIS V2.4 exclusion only; no documented triplet or unpaired Get credit")
            require(all(r["obligation"]=="UNRESOLVED" and r["condition"] is None and r["documented_inventory"]=="unverified" and r["inventory_locator"] is None and r["automatic_probe_allowed"] is False for r in rows.values()), "CIS V2.4 no normative trigger")
            require([f["data_family"] for f in p["subscription_hypotheses"]["families"]]==families and p["subscription_hypotheses"]["state"]=="context_only_not_counted", "CIS V2.4 hypotheses separate")
            continue
        excluded = pid == DMS+"2.3:integration"
        families = [n[3:] for n in rows if n.startswith("Get") and all(v+n[3:] in rows for v in VERBS)]
        require(families == list(EXPECTED[pid]), "exact previously body-reviewed family inventory or structural exclusion")
        unpaired = [r for n,r in rows.items() if n.startswith("Get") and n[3:] not in families]
        require({r["operation"]:r["obligation"] for r in unpaired} == UNPAIRED.get(pid,{}), "independent unpaired Get scope")
        require(m["unpaired_gets"] == [{"operation":r["operation"],"retained_obligation":r["obligation"],"inventory_locator":r["inventory_locator"]} for r in unpaired], "no invented Get partners")
        require(m["scope_state"] == ("UNRESOLVED_AUTHORITY" if excluded else "DOCUMENTED_TRIPLETS_PROVIDER_APPLICATION_CONDITIONAL"), "authority/application boundary")
        if excluded:
            require(m["groups"] == [] and m["convention_evidence"] == [] and m["excluded_structural_families"] == families, "integration never obtains normative rule")
            require(all(r["obligation"] == "UNRESOLVED" for r in rows.values()), "integration obligations unchanged")
            continue
        require(m["excluded_structural_families"] == [], "no undisclosed exclusion")
        require([g["data_family"] for g in m["groups"]] == families, "no missing, duplicate or invented group")
        locs = [l for l in rows["Subscribe"+families[0]]["obligation_evidence"] if ("Get/Subscribe/Unsubscribe" in l["section"] or (pid==TKT10 and l["section"] in ("4.1.3","6.1.3")) or (pid in (TVS21,TVS22) and l["section"]=="4.1.3") or (pid in (TSI21,TSM21,TSM22) and l["section"]=="4.1.3–4.1.4") or (pid==TSI22 and l["section"] in ("4.1.3","4.1.3–4.1.4")) or (pid==VDS20 and l["section"] in ("4.1.3–4.1.4","6.1.3–6.1.4")) or (pid in (VRS20,VRS24) and l["section"] in ("4.1.3","4.1.3–4.1.4","6.1.3–6.1.4")))]
        require(m["convention_evidence"] == locs, "source-backed direct rule")
        require([(l["source_id"],l["printed_pages"]) for l in locs] == CONVENTION[pid], "exact bilingual convention pages")
        for l in locs:
            locator(l)
        core = CORE_OLD if pid in (DMS+"1.0:official",DMS+"2.0:official",DMS+"2.1:official") else set() if pid in (SMS,DOOR,PCS,PCS10,SYSMGMT,SDS10,SDS20,CIS10,CIS20,CIS22,CIS23,JIS10,BLS10,TKT10,TVS21,TVS22,TSI21,TSI22,TSM21,TSM22,VDS20,VRS20,VRS24) else CORE_NEW
        for g in m["groups"]:
            f = g["data_family"]
            ops = {v:rows[v+f] for v in VERBS}
            require(g["operations"] == {v:v+f for v in VERBS}, "no operation/family alias")
            require(g["interaction_role"] == ROLE and all(r["interaction_role"] == ROLE for r in ops.values()), "exact immediate role, not callback")
            require(all(r["documented_inventory"] == "present" and r["automatic_probe_allowed"] is False for r in ops.values()), "documented operations, no probes")
            require(g["inventory_evidence"] == [ops[v]["inventory_locator"] for v in VERBS], "exact printed inventory evidence")
            for l in g["inventory_evidence"]:
                locator(l)
            if pid in (CIS10,CIS20,CIS22,CIS23):
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS),"CIS no independent legacy baseline")
            if pid == JIS10:
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS),"JIS no independent legacy baseline")
            if pid in (VRS20,VRS24):
                controls = ("StartRecordingRRM","StartRecordingERM","PauseRecordingRRM","StopRecording","ForceStopRecording")
                require(set(rows)=={*controls,*g["operations"].values()}, "exact VRS control operations outside family")
                require(all(rows[n]["operation_kind"]=="device_control" and rows[n]["invocation_effect"]=="recording_state_change" and rows[n]["data_family"]=="RecordingControl" and not rows[n]["automatic_probe_allowed"] for n in controls), "VRS control scope and effect")
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS), "VRS no independent legacy baseline")
            if pid == VDS20:
                # List and view commands are not peers of the DisplayState subscription.
                require(set(rows)=={"ListViewCapabilities","SetVideoView","SetNextViewIndex",*g["operations"].values()}, "exact VDS non-family operations")
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS), "VDS no independent legacy baseline")
                require(rows["SetNextViewIndex"]["invocation_effect"]=="view_state_change", "bodyless control is not read-only")
            if pid in (TSI21,TSI22):
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS),"TSI no independent legacy baseline")
            if pid in (TVS21,TVS22):
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS),"TVS no independent legacy baseline")
            if pid == TKT10:
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS),"TKT no independent legacy baseline")
            if pid == BLS10:
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS),"BLS no independent legacy baseline")
            # SDS independent scoped conditional duty is retained in the row, not promoted to an unconditional baseline here.
            if pid in (SDS10,SDS20):
                require(ops["Get"]["obligation"]=="CONDITIONAL" and ops["Get"]["condition"]==(SDS10_CONDITION if pid==SDS10 else SDS20_CONDITION), "independent SDS Get condition retained")
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS[1:]),"no SDS standalone peer trigger")
            if pid in (TSM21,TSM22):
                # The independent Get duty and observed operation support are distinct.
                expected_condition = {"all":[{"fact":fact,"equals":True} for fact in (TSM_FACTS if pid==TSM21 else TSM22_FACTS)[2]]}
                require(set(rows)=={"SetSlaveMode","SetNeutralMode",*g["operations"].values()}, "exact TSM commands outside subscription family")
                require(all(rows[n]["operation_kind"]=="device_control" and rows[n]["data_family"]=="RoleTransition" for n in ("SetSlaveMode","SetNeutralMode")), "TSM command role separation")
                require(ops["Get"]["obligation"]=="CONDITIONAL" and ops["Get"]["condition"]==expected_condition, "TSM scoped Get baseline")
                require(all(ops[v]["obligation"]=="UNRESOLVED" and ops[v]["condition"] is None for v in VERBS[1:]), "TSM peers retain independent unresolved duty")
                require(g["independent_get_baseline"]=="CONDITIONAL" and g["independent_get_condition"]==expected_condition and g["baseline_evidence"]==ops["Get"]["obligation_evidence"], "no conditional baseline loss or promotion")
                for l in g["baseline_evidence"]: locator(l)
                continue
            mandatory = f in core
            require((ops["Get"]["obligation"] == "MANDATORY") == mandatory, "independent core baseline")
            require(g["independent_get_baseline"] == ("MANDATORY" if mandatory else "NOT_ESTABLISHED_BY_THIS_MODEL"), "no baseline promotion/waiver")
            require(g["baseline_evidence"] == (ops["Get"]["obligation_evidence"] if mandatory else []), "preserve independent duty evidence")
            for l in g["baseline_evidence"]:
                locator(l)

def fixture_resolve(observations, target):
    """Synthetic matching only; an origin string is not real proof of provenance."""
    values = {e["support"] for e in observations
              if all(e.get(k) == target[k] for k in FIELDS)
              and e.get("origin") == "independent" and type(e.get("support")) is bool}
    if len(values) == 2:
        return ("CONFLICT", None)
    if len(values) == 1:
        return ("OBSERVED", next(iter(values)))
    return ("UNKNOWN", None)

def fixture_evaluate(model, group, values, applicable, baseline_context=None):
    """Separate direct triggers, conditional consequence, observation and baseline.

    Applicability is an explicit synthetic input, never inferred from support,
    inventory, a mandatory Get, or the absence of an observation.
    """
    g, s, u = (values[v] for v in VERBS)
    baseline = "NOT_ESTABLISHED"
    if group["independent_get_baseline"] == "MANDATORY":
        baseline = "OBSERVED" if g is True else "OBSERVED_ABSENT" if g is False else "UNKNOWN"
    elif group["independent_get_baseline"] == "CONDITIONAL":
        # Explicit scoped context only. A duty is never evidence of support.
        baseline = ("OBSERVED" if g is True else "OBSERVED_ABSENT" if g is False else "UNKNOWN") if baseline_context is True else ("CONDITION_FALSE" if baseline_context is False else "CONDITION_UNRESOLVED")
    result = dict(observed=values.copy(), baseline=baseline, direct=[], closure_required=[],
                  relation="APPLICABILITY_UNRESOLVED", manufacturer_verdict=None)
    if applicable is False:
        result["relation"] = "NOT_APPLICABLE"
    if applicable is not True:
        return result
    for clause in model["direct_clauses"]:
        if values[clause["trigger"]] is True:
            result["direct"].append(clause)
    if any(v is True for v in values.values()):
        result["closure_required"] = list(VERBS)
    completions = [x for x in product((False,True),repeat=3)
                   if all(a is None or a is b for a,b in zip((g,s,u),x))]
    def satisfies(x):
        a,b,c = x
        return (not a or b or c) and (not b or (a and c)) and (not c or (a and b))
    valid = sum(satisfies(x) for x in completions)
    result["relation"] = "INCONSISTENT" if valid == 0 else "SATISFIED_RELATION_ONLY" if valid == len(completions) else "UNDETERMINED"
    return result

def test_fixtures(model, profiles, condition_truth):
    counts = dict(application=0, wrong_scope=0, malformed=0, conflict=0, nonindependent=0, legacy=0)
    byid = {p["profile_id"]:p for p in profiles}
    dms_triggers = sms_nontriggers = door_unresolved = pcs_no_legacy = pcs10_no_legacy = sysmgmt_no_legacy = sds10_no_legacy = sds20_no_legacy = cis10_no_legacy = cis20_no_legacy = cis22_no_legacy = cis23_no_legacy = jis10_no_legacy = bls10_no_legacy = tkt10_no_legacy = tvs21_no_legacy = tvs22_no_legacy = tsi21_no_legacy = tsi22_no_legacy = tsm21_no_legacy = tsm22_no_legacy = vds20_no_legacy = vrs20_no_legacy = vrs24_no_legacy = 0
    for p in model["profiles"]:
        rows = {r["operation"]:r for r in byid[p["profile_id"]]["operations"]}
        for group in p["groups"]:
            targets = [dict(provider="fixture-A", profile=p["profile_id"], service=p["service"],
                            family=group["data_family"], role=ROLE, operation=group["operations"][v]) for v in VERBS]
            for values in product((True,False,None),repeat=3):
                ev = [dict(t,origin="independent",support=x) for t,x in zip(targets,values) if x is not None]
                observed = {v:fixture_resolve(ev,t)[1] for v,t in zip(VERBS,targets)}
                require(tuple(observed.values()) == values, "independent observation roundtrip")
                for applicable in (True,False,None):
                    result = fixture_evaluate(model,group,observed,applicable)
                    require(result["observed"] == observed and result["manufacturer_verdict"] is None, "no invented support/verdict")
                    known = {x for x in values if x is not None}
                    expected = ("INCONSISTENT" if len(known)==2 else
                                "SATISFIED_RELATION_ONLY" if None not in values else "UNDETERMINED") if applicable is True else (
                                "NOT_APPLICABLE" if applicable is False else "APPLICABILITY_UNRESOLVED")
                    require(result["relation"] == expected, "independent relation oracle")
                    direct = []
                    if applicable is True:
                        if values[0] is True: direct.append(CLAUSES[0])
                        if values[1] is True: direct.append(CLAUSES[1])
                        if values[2] is True: direct.append(CLAUSES[2])
                    require(result["direct"] == direct, "direct disjunction versus reverse conjunction")
                    require(result["closure_required"] == (list(VERBS) if applicable is True and True in values else []), "conditional logical consequence only")
                    baseline = ("OBSERVED" if values[0] is True else "OBSERVED_ABSENT" if values[0] is False else "UNKNOWN") if group["independent_get_baseline"]=="MANDATORY" else "NOT_ESTABLISHED"
                    if group["independent_get_baseline"]=="CONDITIONAL": baseline="CONDITION_UNRESOLVED"
                    require(result["baseline"] == baseline, "independent baseline unaffected by group applicability")
                    counts["application"] += 1
            for t in targets:
                for k in FIELDS:
                    e = dict(t,origin="independent",support=True)
                    e[k] = "wrong:"+t[k]
                    require(all(fixture_resolve([e],x)==("UNKNOWN",None) for x in targets), "scope mismatch "+k)
                    counts["wrong_scope"] += 1
                for v in (0,1,"true","false",None,[],{}):
                    require(fixture_resolve([dict(t,origin="independent",support=v)],t)==("UNKNOWN",None), "strict Boolean")
                    counts["malformed"] += 1
                for origin in ("inferred","schema","inventory","normative_duty"):
                    require(fixture_resolve([dict(t,origin=origin,support=True)],t)==("UNKNOWN",None), "not independent")
                    counts["nonindependent"] += 1
                ev = [dict(t,origin="independent",support=x) for x in (True,False)]
                require(fixture_resolve(ev,t)==("CONFLICT",None), "conflict not silently selected or erased")
                counts["conflict"] += 1
            facts = {"same_provider.same_profile.confirmed_support."+group["operations"]["Get"]:True}
            for v in VERBS[1:]:
                if p["profile_id"] in (CIS10,CIS20,CIS22,CIS23):
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED","CIS no standalone peer trigger")
                    if p["profile_id"] == CIS10: cis10_no_legacy += 1
                    elif p["profile_id"] == CIS20: cis20_no_legacy += 1
                    elif p["profile_id"] == CIS22: cis22_no_legacy += 1
                    else: cis23_no_legacy += 1
                    continue
                if p["profile_id"] in (TSM21,TSM22):
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED", "TSM no standalone peer trigger")
                    require(condition_truth(rows[group["operations"]["Get"]]["condition"],facts) is None, "Get support alone does not establish TSM baseline")
                    if p["profile_id"] == TSM21: tsm21_no_legacy += 1
                    else: tsm22_no_legacy += 1
                    continue
                if p["profile_id"] in (VRS20,VRS24):
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED", "VRS no standalone peer trigger")
                    if p["profile_id"] == VRS20: vrs20_no_legacy += 1
                    else: vrs24_no_legacy += 1
                    continue
                if p["profile_id"] == VDS20:
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED", "VDS no standalone peer trigger")
                    vds20_no_legacy += 1
                    continue
                if p["profile_id"] == TSI22:
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED","TSI V2.2 no standalone peer trigger")
                    tsi22_no_legacy += 1
                    continue
                if p["profile_id"] == TSI21:
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED","TSI V2.1 no standalone peer trigger")
                    tsi21_no_legacy += 1
                    continue
                if p["profile_id"] == TVS22:
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED","TVS V2.2 no standalone peer trigger")
                    tvs22_no_legacy += 1
                    continue
                if p["profile_id"] == TVS21:
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED","TVS no standalone peer trigger")
                    tvs21_no_legacy += 1
                    continue
                if p["profile_id"] == TKT10:
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED","TKT no standalone peer trigger")
                    tkt10_no_legacy += 1
                    continue
                if p["profile_id"] == BLS10:
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED","BLS no standalone peer trigger")
                    bls10_no_legacy += 1
                    continue
                if p["profile_id"] == JIS10:
                    require(rows[group["operations"][v]]["condition"] is None and rows[group["operations"][v]]["obligation"]=="UNRESOLVED","JIS no standalone peer trigger")
                    jis10_no_legacy += 1
                    continue
                if p["profile_id"] == DOOR:
                    row = rows[group["operations"][v]]
                    require(row["condition"] is None and row["obligation"] == "UNRESOLVED", "Door has no standalone legacy trigger")
                    door_unresolved += 1
                    continue
                if p["profile_id"] == SYSMGMT:
                    row = rows[group["operations"][v]]
                    require(row["condition"] is None and row["obligation"] == "UNRESOLVED", "SystemManagement has no standalone legacy trigger")
                    sysmgmt_no_legacy += 1
                    continue
                if p["profile_id"] in (SDS10,SDS20):
                    row = rows[group["operations"][v]]
                    require(row["condition"] is None and row["obligation"] == "UNRESOLVED", "SDS has no standalone legacy trigger")
                    require(condition_truth(rows[group["operations"]["Get"]]["condition"],facts) is None,"Get support alone does not establish SDS independent context")
                    if p["profile_id"] == SDS10: sds10_no_legacy += 1
                    else: sds20_no_legacy += 1
                    continue
                if p["profile_id"] == PCS10:
                    row = rows[group["operations"][v]]
                    require(row["condition"] is None and row["obligation"] == "UNRESOLVED", "PCS V1.0 has no standalone legacy trigger")
                    pcs10_no_legacy += 1
                    continue
                if p["profile_id"] == PCS:
                    row = rows[group["operations"][v]]
                    require(row["condition"] is None and row["obligation"] == ("OPTIONAL" if group["data_family"]=="CountingState" else "UNRESOLVED"), "PCS has no standalone legacy trigger")
                    pcs_no_legacy += 1
                    continue
                val = condition_truth(rows[group["operations"][v]]["condition"],facts)
                if p["profile_id"] == SMS:
                    require(val is None,"historical SMS nontrigger")
                    sms_nontriggers += 1
                else:
                    require(val is True,"historical DMS trigger")
                    dms_triggers += 1
                counts["legacy"] += 1
    require(counts == dict(application=8343,wrong_scope=1854,malformed=2163,conflict=309,nonindependent=1236,legacy=84), "exact coverage")
    require((dms_triggers,sms_nontriggers,door_unresolved,pcs_no_legacy,pcs10_no_legacy,sysmgmt_no_legacy,sds10_no_legacy,sds20_no_legacy,cis10_no_legacy,cis20_no_legacy,cis22_no_legacy,cis23_no_legacy)==(80,4,4,4,2,4,2,2,16,16,16,16), "historical discrepancy retained; no standalone Door trigger")
    require(jis10_no_legacy==4,"JIS standalone nontrigger coverage")
    require(bls10_no_legacy==2,"BLS standalone nontrigger coverage")
    require(tkt10_no_legacy==4,"TKT standalone nontrigger coverage")
    require(tvs21_no_legacy==8,"TVS standalone nontrigger coverage")
    require(tvs22_no_legacy==8,"TVS V2.2 standalone nontrigger coverage")
    require(tsi21_no_legacy==2,"TSI V2.1 standalone nontrigger coverage")
    require(tsi22_no_legacy==2,"TSI V2.2 standalone nontrigger coverage")
    require(vrs20_no_legacy==2,"VRS V2.0 standalone nontrigger coverage")
    print("PASSED: VRS V2.0",vrs20_no_legacy,"standalone nontrigger checks")
    require(vrs24_no_legacy==2,"VRS V2.4 standalone nontrigger coverage")
    print("PASSED: VRS V2.4 candidate",vrs24_no_legacy,"standalone nontrigger checks")
    require(vds20_no_legacy==2,"VDS V2.0 standalone nontrigger coverage")
    print("PASSED: VDS V2.0",vds20_no_legacy,"standalone nontrigger checks")
    require(tsm22_no_legacy==2,"TSM V2.2 standalone nontrigger coverage")
    print("PASSED: TSM V2.2",tsm22_no_legacy,"standalone nontrigger checks")
    require(tsm21_no_legacy==2,"TSM V2.1 standalone nontrigger coverage")
    print("PASSED: TSM V2.1",tsm21_no_legacy,"standalone nontrigger checks")
    print("PASSED: TSI V2.2",tsi22_no_legacy,"standalone nontrigger checks")
    print("PASSED: TSI V2.1",tsi21_no_legacy,"standalone nontrigger checks")
    print("PASSED: TVS V2.2",tvs22_no_legacy,"standalone nontrigger checks")
    print("PASSED: TVS V2.1",tvs21_no_legacy,"standalone nontrigger checks")
    print("PASSED: TKT V1.0",tkt10_no_legacy,"standalone nontrigger checks")
    print("PASSED: BLS V1.0",bls10_no_legacy,"standalone nontrigger checks")
    print("PASSED: JIS V1.0",jis10_no_legacy,"standalone nontrigger checks")
    print("PASSED: CIS V1.0",cis10_no_legacy,"standalone nontrigger checks")
    print("PASSED: CIS V2.0",cis20_no_legacy,"standalone nontrigger checks")
    print("PASSED: CIS V2.2",cis22_no_legacy,"standalone nontrigger checks")
    print("PASSED: CIS V2.3",cis23_no_legacy,"standalone nontrigger checks")
    print("PASSED: subscription family fixture checks",sum(counts.values()),counts,"; no provider verdict")

def validate_subscription_family_model(cat, dms, sms, door, pcs, pcs10, sysmgmt, sds10, sds20, cis10, cis20, cis22, cis23, cis24, jis10, bls10, dls10, gnss10, nls10, tkt10, tvs21, tvs22, tsi21, tsi22, tsm21, tsm22, vds20, vls20, vrs20, vrs24, ara24, condition_truth):
    require(cat["subscription_family_model"] == POINTER, "canonical group model catalog pointer")
    state, sdk = load("00_START_HERE/CURRENT_STATE.json"), load("sdk_manifest/manifest_v0.1.json")
    for section in ("audit","sdk"):
        require(state[section]["subscription_family_model"] == POINTER, "state group model pointer")
    require(sdk["operation_model"]["subscription_family_model"] == POINTER, "SDK group model pointer")
    model, schema = load(MODEL), load(SCHEMA)
    Draft202012Validator.check_schema(schema)
    profiles = dms["profiles"]+sms["profiles"]+door["profiles"]+pcs["profiles"]+pcs10["profiles"]+sysmgmt["profiles"]+sds10["profiles"]+sds20["profiles"]+cis10["profiles"]+cis20["profiles"]+cis22["profiles"]+cis23["profiles"]+cis24["profiles"]+jis10["profiles"]+bls10["profiles"]+dls10["profiles"]+gnss10["profiles"]+nls10["profiles"]+tkt10["profiles"]+tvs21["profiles"]+tvs22["profiles"]+tsi21["profiles"]+tsi22["profiles"]+tsm21["profiles"]+tsm22["profiles"]+vds20["profiles"]+vls20["profiles"]+vrs20["profiles"]+vrs24["profiles"]+ara24["profiles"]
    pins = {x["source_id"]:x for x in load("audit_registry/pdf_source_pins_v0.1.json")["sources"]}
    verify_model(model,profiles,pins,schema)
    require(sum(len(p["groups"]) for p in model["profiles"])==103 and sum(len(p["excluded_structural_families"]) for p in model["profiles"])==17, "derived documented and excluded family counts")
    require(sum(len(p["unpaired_gets"]) for p in model["profiles"] if p["scope_state"]!="UNRESOLVED_AUTHORITY")==5 and sum(len(p["unpaired_gets"]) for p in model["profiles"] if p["scope_state"]=="UNRESOLVED_AUTHORITY")==2, "five documented and two structural unpaired Gets preserved")
    require([p["profile_id"] for p in model["profiles"] if p["scope_state"]=="NOT_APPLICABLE_DOCUMENTED_UDP"]==[DLS10, GNSS10, NLS10], "three documented UDP N/A profiles, distinct from authority gap")
    require([p["profile_id"] for p in model["profiles"] if p["scope_state"]=="NOT_APPLICABLE_DOCUMENTED_NON_FAMILY"]==[VLS20, ARA24], "two documented non-family HTTP profiles")
    test_fixtures(model,profiles,condition_truth)
    # Identical operation names do not establish support across authority/version lanes.
    cross = 0
    for pid,other in ((VRS20,VRS24),(VRS24,VRS20)):
        group=next(x for x in model["profiles"] if x["profile_id"]==pid)["groups"][0]
        for verb in VERBS:
            target=dict(provider="fixture-A",profile=pid,service="VideoRecordingService",family="VideoRecordingState",role=ROLE,operation=group["operations"][verb])
            record=dict(target,profile=other,origin="independent",support=True)
            require(fixture_resolve([record],target)==("UNKNOWN",None),"cross-edition VRS support cannot transfer")
            observed={v:None for v in VERBS}
            outcome=fixture_evaluate(model,group,observed,True)
            require(not outcome["closure_required"] and outcome["manufacturer_verdict"] is None and outcome["baseline"]=="NOT_ESTABLISHED","cross-edition VRS no inferred duty")
            cross+=1
    require(cross==6,"exact VRS cross-edition fixture count")
    print("PASSED: VRS V2.0/V2.4",cross,"cross-edition support controls")
    # Preserve both exact edition resolvers and independent baseline cases.
    for pid,publication,edition_facts,resolver,other_pid,other_pub,other_facts in (
            (TSM21,"TRAINSET_V2.1",TSM_FACTS,tsm_fixture_context,TSM22,"TRAINSET_V2.2",TSM22_FACTS),
            (TSM22,"TRAINSET_V2.2",TSM22_FACTS,tsm22_fixture_context,TSM21,"TRAINSET_V2.1",TSM_FACTS)):
        group = next(p for p in model["profiles"] if p["profile_id"]==pid)["groups"][0]
        target = dict(deployment="fixture",provider="provider",profile=pid,service="TrainSetManagementService",family="TrainSetComposition",role="participating_obu",publication=publication)
        count = 0
        for context in product((True,False,None),repeat=2):
            records = [dict(target,fact=f,value=v,origin="independent",evidence_id="fixture:"+f) for f,v in zip(edition_facts[2],context) if v is not None]
            truth = condition_truth(group["independent_get_condition"],resolver(records,target,edition_facts[2]))
            expected_truth = False if False in context else None if None in context else True
            require(truth is expected_truth,"TSM independent scoped baseline oracle")
            for observed, applicable in product((True,False,None),repeat=2):
                values = dict(Get=observed,Subscribe=None,Unsubscribe=None)
                result = fixture_evaluate(model,group,values,applicable,truth)
                expected = ("OBSERVED" if observed is True else "OBSERVED_ABSENT" if observed is False else "UNKNOWN") if expected_truth is True else ("CONDITION_FALSE" if expected_truth is False else "CONDITION_UNRESOLVED")
                require(result["baseline"]==expected and result["observed"]==values and result["manufacturer_verdict"] is None,"TSM baseline independent of group applicability and support")
                require(result["closure_required"]==(list(VERBS) if applicable is True and observed is True else []),"TSM duty alone cannot trigger observed closure")
                count+=1
        require(count==81,"TSM scoped family baseline control count")
        print("PASSED: TSM",publication.removeprefix("TRAINSET_"),"independent scoped family baseline fixtures",count)
        records = [dict(target,fact=f,value=True,origin="independent",evidence_id="fixture:"+f) for f in edition_facts[2]]
        for wrong in ([dict(rec,publication=other_pub) for rec in records],
                      [dict(rec,profile=other_pid) for rec in records],
                      [dict(rec,fact=f) for rec,f in zip(records,other_facts[2])]):
            truth=condition_truth(group["independent_get_condition"],resolver(wrong,target,edition_facts[2]))
            require(truth is None,"cross-edition baseline must remain unresolved")
            result=fixture_evaluate(model,group,dict(Get=None,Subscribe=None,Unsubscribe=None),True,truth)
            require(result["baseline"]=="CONDITION_UNRESOLVED" and not result["closure_required"] and result["manufacturer_verdict"] is None,"cross-edition evidence cannot trigger duty or verdict")
        print("PASSED: TSM",publication.removeprefix("TRAINSET_"),"3 cross-edition baseline controls")
    controls = [
        ("direct Get conjunction",lambda x:x["direct_clauses"][0].update(required_any=["Subscribe"])),
        ("closure unconditional",lambda x:x.update(conditional_closure="unconditional")),
        ("automatic applicability",lambda x:x["policy"].update(default_provider_applicability="TRUE")),
        ("derived support",lambda x:x["policy"].update(closure_does_not_create_support_observation=False)),
        ("manufacturer release",lambda x:x["policy"].update(manufacturer_verdict_allowed=True)),
        ("missing family",lambda x:x["profiles"][0]["groups"].pop()),
        ("duplicate family",lambda x:x["profiles"][0]["groups"].append(copy.deepcopy(x["profiles"][0]["groups"][0]))),
        ("cross family operation",lambda x:x["profiles"][0]["groups"][0]["operations"].update(Subscribe="SubscribeServiceStatus")),
        ("wrong role",lambda x:x["profiles"][0]["groups"][0].update(interaction_role="callback")),
        ("candidate promoted",lambda x:x["profiles"][5].update(xsd_authority="official")),
        ("integration rule",lambda x:x["profiles"][4]["groups"].append(copy.deepcopy(x["profiles"][0]["groups"][0]))),
        ("invented history group",lambda x:x["profiles"][2]["groups"].append(dict(x["profiles"][2]["groups"][0],data_family="UpdateHistory"))),
        ("removed unpaired Get",lambda x:x["profiles"][3]["unpaired_gets"].pop()),
        ("baseline waived",lambda x:x["profiles"][0]["groups"][0].update(independent_get_baseline="NOT_ESTABLISHED_BY_THIS_MODEL")),
        ("baseline invented",lambda x:x["profiles"][6]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("wrong original pin",lambda x:x["profiles"][0]["convention_evidence"][0].update(sha256="0"*64)),
        ("wrong original page",lambda x:x["profiles"][0]["convention_evidence"][0].update(printed_pages=[34])),
        ("baseline source removed",lambda x:x["profiles"][0]["groups"][0]["baseline_evidence"].pop()),
        ("Door invented Retrieve group",lambda x:x["profiles"][7]["groups"].append(dict(x["profiles"][7]["groups"][0],data_family="SpecificDoorOpenState"))),
        ("Door invented independent baseline",lambda x:x["profiles"][7]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("Door copied OpenState inventory locator",lambda x:x["profiles"][7]["groups"][1]["inventory_evidence"].__setitem__(1,x["profiles"][7]["groups"][0]["inventory_evidence"][1])),
    ]
    controls += [
        ("PCS invented Retrieve group",lambda x:x["profiles"][8]["groups"].append(dict(x["profiles"][8]["groups"][0],data_family="SpecificDoorData"))),
        ("PCS invented mandatory baseline",lambda x:x["profiles"][8]["groups"][1].update(independent_get_baseline="MANDATORY")),
        ("PCS cross-family operation",lambda x:x["profiles"][8]["groups"][1]["operations"].update(Subscribe="SubscribeAllData")),
    ]
    controls += [
        ("PCS V1.0 invented CountingState group",lambda x:x["profiles"][9]["groups"].append(dict(x["profiles"][9]["groups"][0],data_family="CountingState"))),
        ("PCS V1.0 invented baseline",lambda x:x["profiles"][9]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("PCS V1.0 later convention substituted",lambda x:x["profiles"][9].update(convention_evidence=x["profiles"][8]["convention_evidence"])),
    ]
    controls += [
        ("SystemManagement invented independent baseline",lambda x:x["profiles"][10]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("SystemManagement successor alias",lambda x:x["profiles"][10].update(profile_id=SMS)),
        ("SystemManagement cross-family operation",lambda x:x["profiles"][10]["groups"][1]["operations"].update(Subscribe="SubscribeDeviceStatus")),
    ]
    controls += [
        ("SDS invented unconditional baseline",lambda x:x["profiles"][11]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("SDS invented Retrieve group",lambda x:x["profiles"][11]["groups"].append(dict(x["profiles"][11]["groups"][0],data_family="LogMessages"))),
        ("SDS wrong convention publication",lambda x:x["profiles"][11].update(convention_evidence=x["profiles"][8]["convention_evidence"])),
    ]
    controls += [
        ("SDS V2.0 invented unconditional baseline",lambda x:x["profiles"][12]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("SDS V2.0 invented Retrieve group",lambda x:x["profiles"][12]["groups"].append(dict(x["profiles"][12]["groups"][0],data_family="LogMessages"))),
        ("SDS V2.0 historical convention substituted",lambda x:x["profiles"][12].update(convention_evidence=x["profiles"][11]["convention_evidence"])),
    ]
    controls += [
        ("CIS invented independent baseline",lambda x:x["profiles"][13]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("CIS invented Retrieve group",lambda x:x["profiles"][13]["groups"].append(dict(x["profiles"][13]["groups"][0],data_family="PartialStopSequence"))),
        ("CIS cross-family operation",lambda x:x["profiles"][13]["groups"][1]["operations"].update(Subscribe="SubscribeAllData")),
        ("CIS wrong convention publication",lambda x:x["profiles"][13].update(convention_evidence=x["profiles"][12]["convention_evidence"])),
        ("CIS copied inventory locator",lambda x:x["profiles"][13]["groups"][7]["inventory_evidence"].__setitem__(0,x["profiles"][13]["groups"][0]["inventory_evidence"][0])),
    ]
    controls += [
        ("CIS V2.0 invented independent baseline",lambda x:x["profiles"][14]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("CIS V2.0 invented Retrieve group",lambda x:x["profiles"][14]["groups"].append(dict(x["profiles"][14]["groups"][0],data_family="PartialStopSequence"))),
        ("CIS V2.0 cross-family operation",lambda x:x["profiles"][14]["groups"][1]["operations"].update(Subscribe="SubscribeAllData")),
        ("CIS V2.0 historical convention substituted",lambda x:x["profiles"][14].update(convention_evidence=x["profiles"][13]["convention_evidence"])),
        ("CIS V2.0 copied inventory locator",lambda x:x["profiles"][14]["groups"][7]["inventory_evidence"].__setitem__(0,x["profiles"][14]["groups"][0]["inventory_evidence"][0])),
        ("CIS V2.2 invented independent baseline",lambda x:x["profiles"][15]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("CIS V2.2 invented Retrieve group",lambda x:x["profiles"][15]["groups"].append(dict(x["profiles"][15]["groups"][0],data_family="PartialStopSequence"))),
        ("CIS V2.2 cross-family operation",lambda x:x["profiles"][15]["groups"][1]["operations"].update(Subscribe="SubscribeAllData")),
        ("CIS V2.2 historical convention substituted",lambda x:x["profiles"][15].update(convention_evidence=x["profiles"][14]["convention_evidence"])),
        ("CIS V2.2 copied inventory locator",lambda x:x["profiles"][15]["groups"][7]["inventory_evidence"].__setitem__(0,x["profiles"][15]["groups"][0]["inventory_evidence"][0])),
        ("CIS V2.3 invented independent baseline",lambda x:x["profiles"][16]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("CIS V2.3 invented Retrieve group",lambda x:x["profiles"][16]["groups"].append(dict(x["profiles"][16]["groups"][0],data_family="PartialStopSequence"))),
        ("CIS V2.3 cross-family operation",lambda x:x["profiles"][16]["groups"][1]["operations"].update(Subscribe="SubscribeAllData")),
        ("CIS V2.3 historical convention substituted",lambda x:x["profiles"][16].update(convention_evidence=x["profiles"][15]["convention_evidence"])),
        ("CIS V2.3 copied inventory locator",lambda x:x["profiles"][16]["groups"][7]["inventory_evidence"].__setitem__(0,x["profiles"][16]["groups"][0]["inventory_evidence"][0])),
    ]
    controls += [
        ("CIS V2.4 invented group",lambda x:x["profiles"][17]["groups"].append(copy.deepcopy(x["profiles"][16]["groups"][0]))),
        ("CIS V2.4 authority promoted",lambda x:x["profiles"][17].update(xsd_authority="official")),
        ("CIS V2.4 exclusion removed",lambda x:x["profiles"][17]["excluded_structural_families"].pop()),
        ("CIS V2.4 fabricated applicable scope",lambda x:x["profiles"][17].update(scope_state="DOCUMENTED_TRIPLETS_PROVIDER_APPLICATION_CONDITIONAL")),
        ("CIS V2.4 inherited convention",lambda x:x["profiles"][17].update(convention_evidence=x["profiles"][16]["convention_evidence"])),
        ("CIS V2.4 structural Get credited as documented",lambda x:x["profiles"][17]["unpaired_gets"].append({"operation":"GetAllData","retained_obligation":"UNRESOLVED","inventory_locator":None})),
    ]
    controls += [
        ("NLS misclassified authority gap",lambda x:x["profiles"][22].update(scope_state="UNRESOLVED_AUTHORITY")),
        ("NLS invented HTTP applicability",lambda x:x["profiles"][22].update(scope_state="DOCUMENTED_TRIPLETS_PROVIDER_APPLICATION_CONDITIONAL")),
        ("NLS invented group",lambda x:x["profiles"][22]["groups"].append(copy.deepcopy(x["profiles"][19]["groups"][0]))),
        ("NLS invented exclusion",lambda x:x["profiles"][22]["excluded_structural_families"].append("Data")),
        ("NLS invented unpaired Get",lambda x:x["profiles"][22]["unpaired_gets"].append({"operation":"GetData","retained_obligation":"UNRESOLVED","inventory_locator":None})),
        ("NLS missing UDP evidence",lambda x:x["profiles"][22]["convention_evidence"].pop()),
        ("NLS copied HTTP convention",lambda x:x["profiles"][22].update(convention_evidence=x["profiles"][19]["convention_evidence"])),
        ("NLS profile aliased to GNSS",lambda x:x["profiles"][22].update(profile_id=GNSS10)),
        ("GNSS misclassified authority gap",lambda x:x["profiles"][21].update(scope_state="UNRESOLVED_AUTHORITY")),
        ("GNSS invented HTTP applicability",lambda x:x["profiles"][21].update(scope_state="DOCUMENTED_TRIPLETS_PROVIDER_APPLICATION_CONDITIONAL")),
        ("GNSS invented group",lambda x:x["profiles"][21]["groups"].append(copy.deepcopy(x["profiles"][19]["groups"][0]))),
        ("GNSS invented exclusion",lambda x:x["profiles"][21]["excluded_structural_families"].append("Data")),
        ("GNSS invented unpaired Get",lambda x:x["profiles"][21]["unpaired_gets"].append({"operation":"GetData","retained_obligation":"UNRESOLVED","inventory_locator":None})),
        ("GNSS missing UDP evidence",lambda x:x["profiles"][21]["convention_evidence"].pop()),
        ("GNSS copied HTTP convention",lambda x:x["profiles"][21].update(convention_evidence=x["profiles"][19]["convention_evidence"])),
        ("GNSS profile aliased to DLS",lambda x:x["profiles"][21].update(profile_id=DLS10)),
        ("DLS misclassified authority gap",lambda x:x["profiles"][20].update(scope_state="UNRESOLVED_AUTHORITY")),
        ("DLS invented HTTP applicability",lambda x:x["profiles"][20].update(scope_state="DOCUMENTED_TRIPLETS_PROVIDER_APPLICATION_CONDITIONAL")),
        ("DLS invented group",lambda x:x["profiles"][20]["groups"].append(copy.deepcopy(x["profiles"][19]["groups"][0]))),
        ("DLS invented exclusion",lambda x:x["profiles"][20]["excluded_structural_families"].append("Data")),
        ("DLS invented unpaired Get",lambda x:x["profiles"][20]["unpaired_gets"].append({"operation":"GetData","retained_obligation":"UNRESOLVED","inventory_locator":None})),
        ("DLS missing UDP evidence",lambda x:x["profiles"][20]["convention_evidence"].pop()),
        ("DLS copied HTTP convention",lambda x:x["profiles"][20].update(convention_evidence=x["profiles"][19]["convention_evidence"])),
        ("BLS falsely marked UDP N/A",lambda x:x["profiles"][19].update(scope_state="NOT_APPLICABLE_DOCUMENTED_UDP")),
        ("BLS invented independent baseline",lambda x:x["profiles"][19]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("BLS missing family",lambda x:x["profiles"][19]["groups"].pop()),
        ("BLS wrong peer",lambda x:x["profiles"][19]["groups"][0]["operations"].update(Subscribe="SubscribeAllData")),
        ("BLS wrong convention publication",lambda x:x["profiles"][19].update(convention_evidence=x["profiles"][16]["convention_evidence"])),
        ("JIS invented independent baseline",lambda x:x["profiles"][18]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("JIS invented List group",lambda x:x["profiles"][18]["groups"].append(dict(x["profiles"][18]["groups"][0],data_family="AllRoutes"))),
        ("JIS cross-family operation",lambda x:x["profiles"][18]["groups"][1]["operations"].update(Subscribe="SubscribeAllData")),
        ("JIS wrong convention publication",lambda x:x["profiles"][18].update(convention_evidence=x["profiles"][16]["convention_evidence"])),
    ]
    controls += [
        ("TKT invented independent baseline",lambda x:x["profiles"][23]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("TKT invented Retrieve group",lambda x:x["profiles"][23]["groups"].append(dict(x["profiles"][23]["groups"][0],data_family="TariffInformation"))),
        ("TKT cross-family operation",lambda x:x["profiles"][23]["groups"][1]["operations"].update(Subscribe="SubscribeCurrentTariffInformation")),
        ("TKT missing family",lambda x:x["profiles"][23]["groups"].pop()),
        ("TKT wrong convention publication",lambda x:x["profiles"][23].update(convention_evidence=x["profiles"][16]["convention_evidence"])),
        ("TKT falsely marked UDP N/A",lambda x:x["profiles"][23].update(scope_state="NOT_APPLICABLE_DOCUMENTED_UDP")),
    ]
    controls += [
        ("TVS invented independent baseline",lambda x:x["profiles"][24]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("TVS invented Retrieve group",lambda x:x["profiles"][24]["groups"].append(dict(x["profiles"][24]["groups"][0],data_family="TripData"))),
        ("TVS cross-family operation",lambda x:x["profiles"][24]["groups"][1]["operations"].update(Subscribe="SubscribeCurrentStopPoint")),
        ("TVS missing family",lambda x:x["profiles"][24]["groups"].pop()),
        ("TVS wrong convention publication",lambda x:x["profiles"][24].update(convention_evidence=x["profiles"][23]["convention_evidence"])),
        ("TVS falsely marked UDP N/A",lambda x:x["profiles"][24].update(scope_state="NOT_APPLICABLE_DOCUMENTED_UDP")),
    ]
    controls += [
        ("TVS22 invented independent baseline",lambda x:x["profiles"][25]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("TVS22 invented Retrieve group",lambda x:x["profiles"][25]["groups"].append(dict(x["profiles"][25]["groups"][0],data_family="TripData"))),
        ("TVS22 stale family alias",lambda x:x["profiles"][25]["groups"][0]["operations"].update(Subscribe="SubscribeCurrentStopPoint")),
        ("TVS22 cross-family operation",lambda x:x["profiles"][25]["groups"][1]["operations"].update(Subscribe="SubscribeCurrentTariffStop")),
        ("TVS22 missing family",lambda x:x["profiles"][25]["groups"].pop()),
        ("TVS22 wrong convention publication",lambda x:x["profiles"][25].update(convention_evidence=x["profiles"][24]["convention_evidence"])),
        ("TVS22 falsely marked UDP N/A",lambda x:x["profiles"][25].update(scope_state="NOT_APPLICABLE_DOCUMENTED_UDP")),
    ]
    controls.extend([
        ("TSI21 invented independent baseline",lambda x:x["profiles"][26]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("TSI21 missing family",lambda x:x["profiles"][26]["groups"].pop()),
        ("TSI21 parameterized Retrieve alias",lambda x:x["profiles"][26]["groups"][0]["operations"].update(Get="RetrieveTrainSetComposition")),
        ("TSI21 wrong convention publication",lambda x:x["profiles"][26].update(convention_evidence=x["profiles"][25]["convention_evidence"])),
        ("TSI21 falsely marked UDP N/A",lambda x:x["profiles"][26].update(scope_state="NOT_APPLICABLE_DOCUMENTED_UDP")),
        ("TSI21 invented unpaired Get",lambda x:x["profiles"][26]["unpaired_gets"].append({"operation":"GetTrainSetComposition","retained_obligation":"UNRESOLVED","inventory_locator":None})),
    ])
    controls.extend([
        ("TSI22 invented independent baseline",lambda x:x["profiles"][27]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("TSI22 missing family",lambda x:x["profiles"][27]["groups"].pop()),
        ("TSI22 parameterized Retrieve alias",lambda x:x["profiles"][27]["groups"][0]["operations"].update(Get="RetrieveTrainSetComposition")),
        ("TSI22 wrong convention publication",lambda x:x["profiles"][27].update(convention_evidence=x["profiles"][26]["convention_evidence"])),
        ("TSI22 falsely marked UDP N/A",lambda x:x["profiles"][27].update(scope_state="NOT_APPLICABLE_DOCUMENTED_UDP")),
        ("TSI22 invented unpaired Get",lambda x:x["profiles"][27]["unpaired_gets"].append({"operation":"GetTrainSetComposition","retained_obligation":"UNRESOLVED","inventory_locator":None})),
    ])
    controls.extend([
        ("TSM invented unconditional baseline",lambda x:x["profiles"][28]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("TSM erased conditional baseline",lambda x:x["profiles"][28]["groups"][0].update(independent_get_baseline="NOT_ESTABLISHED_BY_THIS_MODEL")),
        ("TSM missing condition",lambda x:x["profiles"][28]["groups"][0].pop("independent_get_condition")),
        ("TSM circular support condition",lambda x:x["profiles"][28]["groups"][0]["independent_get_condition"]["all"][0].update(fact="same_provider.same_profile.confirmed_support.GetTrainSetComposition")),
        ("TSM missing baseline evidence",lambda x:x["profiles"][28]["groups"][0].update(baseline_evidence=[])),
        ("TSM command substituted for Get",lambda x:x["profiles"][28]["groups"][0]["operations"].update(Get="SetNeutralMode")),
        ("TSM wrong convention publication",lambda x:x["profiles"][28].update(convention_evidence=x["profiles"][27]["convention_evidence"])),
        ("TSM missing ordinary family",lambda x:x["profiles"][28]["groups"].pop()),
    ])
    controls.extend([
        ("TSM22 invented unconditional baseline",lambda x:x["profiles"][29]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("TSM22 erased conditional baseline",lambda x:x["profiles"][29]["groups"][0].update(independent_get_baseline="NOT_ESTABLISHED_BY_THIS_MODEL")),
        ("TSM22 missing condition",lambda x:x["profiles"][29]["groups"][0].pop("independent_get_condition")),
        ("TSM22 wrong edition condition",lambda x:x["profiles"][29]["groups"][0].update(independent_get_condition=x["profiles"][28]["groups"][0]["independent_get_condition"])),
        ("TSM22 wrong edition baseline evidence",lambda x:x["profiles"][29]["groups"][0].update(baseline_evidence=x["profiles"][28]["groups"][0]["baseline_evidence"])),
        ("TSM22 command substituted for Get",lambda x:x["profiles"][29]["groups"][0]["operations"].update(Get="SetNeutralMode")),
        ("TSM22 wrong convention publication",lambda x:x["profiles"][29].update(convention_evidence=x["profiles"][28]["convention_evidence"])),
        ("TSM22 missing ordinary family",lambda x:x["profiles"][29]["groups"].pop()),
        ("VDS missing family",lambda x:x["profiles"][30]["groups"].pop()),
        ("VDS List substituted for Get",lambda x:x["profiles"][30]["groups"][0]["operations"].update(Get="ListViewCapabilities")),
        ("VDS control substituted for Get",lambda x:x["profiles"][30]["groups"][0]["operations"].update(Get="SetNextViewIndex")),
        ("VDS mandatory baseline",lambda x:x["profiles"][30]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("VDS invented baseline evidence",lambda x:x["profiles"][30]["groups"][0].update(baseline_evidence=x["profiles"][30]["convention_evidence"])),
        ("VDS wrong convention",lambda x:x["profiles"][30].update(convention_evidence=x["profiles"][29]["convention_evidence"])),
        ("VDS unpaired Get invention",lambda x:x["profiles"][30]["unpaired_gets"].append({"operation":"ListViewCapabilities","retained_obligation":"UNRESOLVED","inventory_locator":x["profiles"][30]["groups"][0]["inventory_evidence"][0]})),
    ])
    controls.extend([
        ("VLS missing profile",lambda x:x["profiles"].pop(31)),
        ("VLS falsely marked UDP",lambda x:x["profiles"][31].update(scope_state="NOT_APPLICABLE_DOCUMENTED_UDP")),
        ("VLS falsely marked authority gap",lambda x:x["profiles"][31].update(scope_state="UNRESOLVED_AUTHORITY")),
        ("VLS falsely marked triplet",lambda x:x["profiles"][31].update(scope_state="DOCUMENTED_TRIPLETS_PROVIDER_APPLICATION_CONDITIONAL")),
        ("VLS invented group",lambda x:x["profiles"][31]["groups"].append(copy.deepcopy(x["profiles"][30]["groups"][0]))),
        ("VLS invented exclusion",lambda x:x["profiles"][31]["excluded_structural_families"].append("LiveStreams")),
        ("VLS invented unpaired Get",lambda x:x["profiles"][31]["unpaired_gets"].append({"operation":"ListAllLiveStreams","retained_obligation":"UNRESOLVED","inventory_locator":None})),
        ("VLS wrong convention",lambda x:x["profiles"][31].update(convention_evidence=x["profiles"][30]["convention_evidence"])),
    ])
    controls.extend([
        ("VRS missing profile",lambda x:x["profiles"].pop(32)),
        ("VRS missing family",lambda x:x["profiles"][32]["groups"].pop()),
        ("VRS control substituted for Get",lambda x:x["profiles"][32]["groups"][0]["operations"].update(Get="StartRecordingRRM")),
        ("VRS force stop substituted for Unsubscribe",lambda x:x["profiles"][32]["groups"][0]["operations"].update(Unsubscribe="ForceStopRecording")),
        ("VRS mandatory baseline",lambda x:x["profiles"][32]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("VRS invented baseline evidence",lambda x:x["profiles"][32]["groups"][0].update(baseline_evidence=x["profiles"][32]["convention_evidence"])),
        ("VRS wrong convention",lambda x:x["profiles"][32].update(convention_evidence=x["profiles"][31]["convention_evidence"])),
        ("VRS unpaired Get invention",lambda x:x["profiles"][32]["unpaired_gets"].append({"operation":"StartRecordingRRM","retained_obligation":"UNRESOLVED","inventory_locator":x["profiles"][32]["groups"][0]["inventory_evidence"][0]})),
    ])
    controls.extend([
        ("VRS24 missing profile",lambda x:x["profiles"].pop(33)),
        ("VRS24 official relabel",lambda x:x["profiles"][33].update(xsd_authority="official")),
        ("VRS24 historical identity",lambda x:x["profiles"][33].update(profile_id=VRS20)),
        ("VRS24 missing family",lambda x:x["profiles"][33]["groups"].pop()),
        ("VRS24 control peer",lambda x:x["profiles"][33]["groups"][0]["operations"].update(Get="StartRecordingRRM")),
        ("VRS24 force stop peer",lambda x:x["profiles"][33]["groups"][0]["operations"].update(Unsubscribe="ForceStopRecording")),
        ("VRS24 mandatory baseline",lambda x:x["profiles"][33]["groups"][0].update(independent_get_baseline="MANDATORY")),
        ("VRS24 wrong inventory source",lambda x:x["profiles"][33]["groups"][0].update(inventory_evidence=x["profiles"][32]["groups"][0]["inventory_evidence"])),
        ("VRS24 invented baseline evidence",lambda x:x["profiles"][33]["groups"][0].update(baseline_evidence=x["profiles"][33]["convention_evidence"])),
        ("VRS24 wrong convention",lambda x:x["profiles"][33].update(convention_evidence=x["profiles"][31]["convention_evidence"])),
    ])
    controls.extend([
        ("ARA missing profile",lambda x:x["profiles"].pop(34)),
        ("ARA official promotion",lambda x:x["profiles"][34].update(xsd_authority="official")),
        ("ARA falsely marked UDP",lambda x:x["profiles"][34].update(scope_state="NOT_APPLICABLE_DOCUMENTED_UDP")),
        ("ARA falsely marked authority gap",lambda x:x["profiles"][34].update(scope_state="UNRESOLVED_AUTHORITY")),
        ("ARA invented family",lambda x:x["profiles"][34]["groups"].append(copy.deepcopy(x["profiles"][33]["groups"][0]))),
        ("ARA invented exclusion",lambda x:x["profiles"][34]["excluded_structural_families"].append("RadioTelegram")),
        ("ARA invented Get",lambda x:x["profiles"][34]["unpaired_gets"].append({"operation":"SendTelegram","retained_obligation":"UNRESOLVED","inventory_locator":None})),
        ("ARA wrong convention",lambda x:x["profiles"][34].update(convention_evidence=x["profiles"][31]["convention_evidence"])),
    ])
    require(len(controls)==182,"exact group negative control inventory")
    for name, mutate in controls:
        trial = copy.deepcopy(model)
        mutate(trial)
        try:
            verify_model(trial,profiles,pins,schema)
        except (ValueError,ValidationError):
            print("OK  subscription model negative control rejected:",name)
        else:
            raise ValueError("subscription model negative control accepted: "+name)
    print("PASSED: canonical subscription model; 103 documented families / 17 excluded structural families / 5 documented unpaired Gets + 2 integration-only Gets (7 total); 3 documented UDP N/A profiles; 2 documented HTTP non-family profiles; 182 rejected controls; historical rows preserved")
