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
