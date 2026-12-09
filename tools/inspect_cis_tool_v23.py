#!/usr/bin/env python3
"""Read-only, bounded first-source proposal for the official CIS V2.3 XLSX.

No workbook execution, formula evaluation, external link resolution, or raw
source publication. Outputs structural inventory and bounded locator hints.
"""
from __future__ import annotations

import hashlib
import io
import json
import posixpath
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

SOURCE_ID = "CIS_TOOL_V2.3"
URL = "https://www.vdv.de/ibis-ip-customerinformationservice-v2.3-tool.xlsx?forced=true"
REGISTRY = Path("audit_registry/cis_v23_supplementary_sources_v0.1.json")
MAX_DOWNLOAD = 32 * 1024 * 1024
MAX_TOTAL = 128 * 1024 * 1024
MAX_PART = 32 * 1024 * 1024
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
PKG = "{http://schemas.openxmlformats.org/package/2006/relationships}"
FAMILIES = (
    "AllData", "CurrentAnnouncement", "CurrentConnectionInformation",
    "CurrentDisplayContent", "CurrentStopPoint", "CurrentStopIndex",
    "TripData", "VehicleData", "PartialStopSequence",
)
KEYS = re.compile(
    r"mandatory|optional|required|supported|not supported|"
    r"operation|subscribe|unsubscribe|callback|heartbeat|"
    r"pflicht|verpflicht|unterstütz|empfehl|anwendung|"
    r"min.?max|version|legende|legend|überblick|overview|"
    r"alldata|partialstopsequence", re.IGNORECASE
)


# Independent searches across stored literal text, never a support verdict.
OPS = tuple(verb + family for family in FAMILIES[:-1] for verb in ("Get", "Subscribe", "Unsubscribe")) + ("RetrievePartialStopSequence",)
OP_NAMES = re.compile(r"\b(?:" + "|".join(OPS) + r")\b", re.IGNORECASE)
DUTY = re.compile(r"\b(?:mandatory|optional|required|supported|support|subscribe|unsubscribe|callback|heartbeat|acknowledg\w*|must|shall)\b|verpflicht\w*|unterstütz\w*|muss|pflicht", re.IGNORECASE)
# Widen the disproof search for obligation and transport wording without
# treating absence of a match as proof. Retain the previous scan unchanged.
ADDITIONAL_DUTY = re.compile(
    r"obligator\w*|erforder\w*|zwing\w*|notwendig\w*|müssen|"
    r"\bsoll(?:te|ten|en)?\b|\bdarf\b|\bdürfen\b|"
    r"\b(?:necessary|obligatory|should|may|needs?|needed|HTTP|ACK|POST|"
    r"notification|registration|operation|operations)\b|"
    r"\b(?:has|have)\s+to\b|abonn\w*|quitt\w*|bestätig\w*|rückmeld\w*",
    re.IGNORECASE,
)
MAX_CONTEXT_CELLS = 500
MAX_CONTEXT_LENGTH = 1600
TARGET_ROWS = {
    "Deckblatt": {5, 6, 7, 8},
    "Overview CIS": set(range(5, 15)),
    "OP AllData": {1, 2, 3, 4, 5, 6, 67},
    "OP CurrentStopPoint": {1, 2, 3, 4, 5, 6, 38},
    "OP TripData": {1, 2, 3, 4, 5, 6, 43},
    "OP PartialStopSequence": {1, 2, 3, 4, 5, 6, 39},
    "GDC DisplayContentRef": {24, 47},
    "DisplayContentRef": {24, 47},
}


def check_url(url):
    u = urllib.parse.urlsplit(url)
    if u.scheme != "https" or u.hostname not in {"www.vdv.de", "vdv.de"} or u.username or u.password:
        raise RuntimeError("Unexpected redirect outside the official VDV HTTPS host")


class OfficialRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        check_url(newurl)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def acquire():
    check_url(URL)
    opener = urllib.request.build_opener(OfficialRedirect)
    req = urllib.request.Request(URL, headers={
        "User-Agent": "VDV301-Audit-Static-XLSX/0.1",
        "Accept": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet,*/*;q=0.1",
    })
    with opener.open(req, timeout=120) as response:
        final = response.geturl()
        check_url(final)
        data = response.read(MAX_DOWNLOAD + 1)
    if len(data) > MAX_DOWNLOAD or not data.startswith(b"PK\x03\x04"):
        raise RuntimeError("Download is oversized or not an XLSX ZIP")
    return data, final


def xml(z, name):
    info = z.getinfo(name)
    if info.file_size > MAX_PART:
        raise RuntimeError("Oversized XML part")
    data = z.read(info)
    if re.search(br"<!\s*(DOCTYPE|ENTITY)\b", data, re.IGNORECASE):
        raise RuntimeError("DTD/entity declarations refused")
    return ET.fromstring(data)


def short_literal(value, limit=72):
    return value if len(value) <= limit else None


def inspect(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        infos = z.infolist()
        names = [i.filename for i in infos]
        if (
            len(infos) > 2000 or len(set(names)) != len(names)
            or sum(i.file_size for i in infos) > MAX_TOTAL
            or any(i.file_size > MAX_PART or i.flag_bits & 1 for i in infos)
            or any(n.startswith("/") or "\\" in n or ".." in n.split("/") for n in names)
        ):
            raise RuntimeError("Unsafe ZIP layout")
        if z.testzip() is not None:
            raise RuntimeError("ZIP CRC mismatch")
        if any("vbaproject" in n.lower() or n.lower().startswith("xl/macrosheets/") for n in names):
            raise RuntimeError("Unexpected macro-bearing workbook; manual review required")
        types = xml(z, "[Content_Types].xml")
        if not any(
            t.attrib.get("PartName") == "/xl/workbook.xml"
            and t.attrib.get("ContentType") == "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"
            for t in types
        ):
            raise RuntimeError("Unexpected workbook content type")
        wb = xml(z, "xl/workbook.xml")
        relationships = xml(z, "xl/_rels/workbook.xml.rels")
        targets = {v.attrib["Id"]: v.attrib for v in relationships.findall(PKG + "Relationship")}
        shared = []
        if "xl/sharedStrings.xml" in names:
            shared = [
                "".join(t.text or "" for t in si.iter(NS + "t"))
                for si in xml(z, "xl/sharedStrings.xml").findall(NS + "si")
            ]
        sheets = []
        context_total = 0
        for sh in wb.find(NS + "sheets"):
            rel = targets[sh.attrib[REL + "id"]]
            if rel.get("TargetMode") == "External":
                raise RuntimeError("External sheet target refused")
            target = rel["Target"]
            part = target.lstrip("/") if target.startswith("/") else posixpath.normpath("xl/" + target)
            if not part.startswith("xl/worksheets/") or part not in names:
                raise RuntimeError("Unexpected sheet relationship target")
            root = xml(z, part)
            dim = root.find(NS + "dimension")
            header = []
            matches = []
            match_count = 0
            literals = formulas = cells = 0
            family_hits = {name: 0 for name in FAMILIES}
            target_cells = []
            operation_name_hits = []
            duty_hits = []
            duty_count = op_count = 0
            literal_rows = {}
            context_hits = []
            sheet_name = sh.attrib["name"]
            target_rows = TARGET_ROWS.get(sheet_name, {1, 2, 3, 4, 5, 6} if sheet_name.startswith("OP ") else set())
            for c in root.iter(NS + "c"):
                cells += 1
                addr = c.attrib.get("r", "")
                if c.find(NS + "f") is not None:
                    formulas += 1
                    continue  # never interpret formula or cached result as evidence
                v = c.find(NS + "v")
                typ = c.attrib.get("t")
                if typ == "s" and v is not None and v.text is not None:
                    value = shared[int(v.text)]
                elif typ == "inlineStr":
                    value = "".join(t.text or "" for t in c.iter(NS + "t"))
                elif typ == "str" and v is not None:
                    value = v.text or ""
                elif typ in (None, "n", "b") and v is not None and v.text is not None:
                    row_match = re.search(r"\d+$", addr)
                    if row_match and int(row_match.group()) in target_rows:
                        target_cells.append({"cell": addr, "stored_scalar": v.text, "type": typ or "n", "style": c.attrib.get("s")})
                    continue
                else:
                    continue
                value = value.strip()
                if not value:
                    continue
                literals += 1
                for family in FAMILIES:
                    if family.lower() in value.lower():
                        family_hits[family] += 1
                row = re.search(r"\d+$", addr)
                if row and int(row.group()) in target_rows:
                    target_cells.append({"cell": addr, "literal": value[:1200], "literal_length": len(value), "truncated": len(value) > 1200, "style": c.attrib.get("s")})
                found_ops = list(dict.fromkeys(m.group(0) for m in OP_NAMES.finditer(value)))
                if found_ops:
                    op_count += 1
                    if len(operation_name_hits) < 60:
                        operation_name_hits.append({"cell": addr, "names": found_ops})
                if row:
                    literal_rows.setdefault(int(row.group()), []).append((addr, value))
                found_duty = list(dict.fromkeys(m.group(0) for m in DUTY.finditer(value)))
                additional = list(dict.fromkeys(m.group(0) for m in ADDITIONAL_DUTY.finditer(value)))
                if found_duty or additional or found_ops:
                    context_total += 1
                    if context_total > MAX_CONTEXT_CELLS:
                        raise RuntimeError("Context export bound exceeded; refine targeted review")
                    context_hits.append({
                        "cell": addr, "previous_duty_terms": found_duty,
                        "additional_terms": additional, "exact_operation_names": found_ops,
                        "literal": value[:MAX_CONTEXT_LENGTH], "literal_length": len(value),
                        "truncated": len(value) > MAX_CONTEXT_LENGTH,
                        "style": c.attrib.get("s"),
                    })
                if found_duty:
                    duty_count += 1
                    if len(duty_hits) < 60:
                        duty_hits.append({"cell": addr, "keywords": found_duty, "literal_length": len(value)})
                label = short_literal(value)
                if row and int(row.group()) <= 12 and len(header) < 18 and label is not None:
                    header.append({"cell": addr, "literal": label, "style": c.attrib.get("s")})
                if KEYS.search(value):
                    match_count += 1
                    if len(matches) < 50:
                        matches.append({
                            "cell": addr,
                            "keyword": KEYS.search(value).group(0),
                            "style": c.attrib.get("s"),
                            "literal_length": len(value),
                        })
            for hit in context_hits:
                row_number = int(re.search(r"\d+$", hit["cell"]).group())
                hit["same_row_short_labels"] = [
                    {"cell": addr, "literal": value}
                    for addr, value in literal_rows.get(row_number, [])
                    if addr != hit["cell"] and len(value) <= 72
                ][:12]
            sheets.append({
                "name": sh.attrib["name"],
                "state": sh.attrib.get("state", "visible"),
                "part": part,
                "dimension": None if dim is None else dim.attrib.get("ref"),
                "stored_cells": cells,
                "literal_text_cells": literals,
                "formula_cells_not_evaluated": formulas,
                "header_literal_samples": header,
                "keyword_match_count": match_count,
                "first_keyword_locators": matches,
                "family_text_hit_counts": family_hits,
                "targeted_rows": sorted(target_rows),
                "targeted_literal_and_scalar_cells": target_cells,
                "exact_operation_name_match_cells": op_count,
                "exact_operation_name_locators": operation_name_hits,
                "duty_transport_match_cells": duty_count,
                "duty_transport_locators": duty_hits,
                "duty_transport_locator_limit": 60,
                "bounded_duty_contexts": context_hits,
                "merge_count": len(list(root.iter(NS + "mergeCell"))),
                "hyperlink_count_not_followed": len(list(root.iter(NS + "hyperlink"))),
            })
        return {
            "zip_crc": "PASS",
            "zip_entries": len(infos),
            "zip_total_uncompressed_bytes": sum(i.file_size for i in infos),
            "shared_string_count": len(shared),
            "external_link_parts_not_opened": sum(n.startswith("xl/externalLinks/") for n in names),
            "connection_parts_not_opened": sum(n == "xl/connections.xml" for n in names),
            "defined_name_count_not_evaluated": len(list(wb.iter(NS + "definedName"))),
            "sheets": sheets,
            "bounded_duty_context_total": context_total,
            "bounded_duty_context_limit": MAX_CONTEXT_CELLS,
            "bounded_duty_context_max_literal_length": MAX_CONTEXT_LENGTH,
        }


def main():
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    source, = [s for s in registry["sources"] if s["source_id"] == SOURCE_ID]
    if source["official_url"] != URL:
        raise RuntimeError("Unexpected source URL")
    data, final = acquire()
    digest = hashlib.sha256(data).hexdigest()
    pin = source.get("expected_sha256")
    if pin is not None and (
        digest != pin or len(data) != source.get("expected_size_bytes")
    ):
        raise RuntimeError("SOURCE_CHANGED_SINCE_AUDIT: auxiliary workbook mismatch")
    result = {
        "status": "UNTRUSTED_FIRST_PIN_PROPOSAL_not_pinned_audit_authority" if pin is None
        else "EXACT_BYTE_REPEAT_VERIFIED_pending_independent_review",
        "source_id": SOURCE_ID,
        "official_url": URL,
        "final_url": final,
        "sha256": digest,
        "size_bytes": len(data),
        "raw_workbook_in_artifact": False,
        "formulas_executed": False,
        "external_connections_followed": False,
        "inventory": inspect(data),
    }
    out = Path("audit-cis-workbook")
    out.mkdir(exist_ok=False)
    (out / "workbook_inventory.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k != "inventory"}, indent=2))
    print("Sheets inventoried:", len(result["inventory"]["sheets"]))


if __name__ == "__main__":
    main()
