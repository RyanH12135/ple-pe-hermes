# Copyright 2026 PLE-PE-Hermes Contributors
# Licensed under the Apache License, Version 2.0

"""Deterministic zero-token pre-flight recon and deliverable diffing.

Runs fast read-only commands inside the task container to:
1. Build a compact workspace & MCP inventory before Phase 1 starts (highlighting
   addenda, revisions, emails, CAD/BIM/drawing files, and installed engineering
   libraries) without creating any files inside deliverable directories.
2. Snapshot baseline files and later compute an objective deliverable diff
   (including ZIP archive members and Excel formula error checks) for the
   Independent Adversarial PE Auditor.
"""

from __future__ import annotations

import dataclasses
import json
import re
import shlex
from typing import Any

import taskbridge

RECON_SCRIPT = r"""
import importlib.util, json, os, re, shutil, sys

WORKDIR = sys.argv[1] if len(sys.argv) > 1 else "/app"
ROOTS = []
for candidate in (WORKDIR, "/app", "/filesystem"):
    if candidate and os.path.isdir(candidate):
        real = os.path.realpath(candidate)
        if real not in [os.path.realpath(r) for r in ROOTS]:
            ROOTS.append(candidate)

SKIP_DIRS = {
    ".git", "__pycache__", "node_modules", ".venv", "venv", ".cache",
    ".mypy_cache", ".pytest_cache", "site-packages",
}
PRIORITY_RE = re.compile(
    r"addend|rev(?:ision)?|bulletin|rfi|comment|markup|eor|plan.?check|"
    r"email|memo|correspond|change|supersede|errata|update|modif|corrig|"
    r"submittal|disposit|review|approval|binding|permit|order|letter|notice",
    re.I,
)
ENG_EXTS = {
    ".ifc", ".dxf", ".dwg", ".pdf", ".xlsx", ".xlsm", ".xls", ".docx",
    ".doc", ".pptx", ".csv", ".py", ".fds", ".idf", ".inp", ".json",
    ".yaml", ".yml", ".xml", ".png", ".jpg", ".jpeg", ".tif", ".tiff", ".svg",
}

files = []
baseline = {}
priority_files = []
ext_counts = {}
total_count = 0

for root in ROOTS:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            d for d in dirnames
            if d not in SKIP_DIRS and not (dirpath == "/app" and d == "tools")
        )
        for fname in sorted(filenames):
            full = os.path.join(dirpath, fname)
            try:
                st = os.lstat(full)
            except OSError:
                continue
            total_count += 1
            baseline[full] = [st.st_size, round(st.st_mtime, 3)]
            ext = os.path.splitext(fname)[1].lower()
            ext_counts[ext or "(none)"] = ext_counts.get(ext or "(none)", 0) + 1
            if PRIORITY_RE.search(full):
                priority_files.append([full, st.st_size])
            if len(files) < 220:
                files.append([full, st.st_size])

bins = {
    name: bool(shutil.which(name))
    for name in ("python3", "libreoffice", "soffice", "pdftoppm", "pdftotext", "gs", "unzip", "zip")
}
pkgs = {}
for pkg in (
    "numpy", "scipy", "pandas", "openpyxl", "docx", "fitz", "pdfplumber",
    "pypdf", "PIL", "matplotlib", "shapely", "ifcopenshell", "ezdxf",
    "trimesh", "pint", "pulp", "cvxpy", "ortools", "lxml", "reportlab",
):
    pkgs[pkg] = importlib.util.find_spec(pkg) is not None

print(json.dumps({
    "roots": ROOTS,
    "total_files": total_count,
    "ext_counts": ext_counts,
    "priority_files": priority_files[:80],
    "files": files,
    "baseline": baseline,
    "bins": bins,
    "pkgs": pkgs,
}))
"""

DIFF_SCRIPT = r"""
import io, json, os, sys, xml.etree.ElementTree as ET, zipfile

BASELINE_PATH = sys.argv[1]
WORKDIR = sys.argv[2] if len(sys.argv) > 2 else "/app"

with open(BASELINE_PATH, "r", encoding="utf-8") as fh:
    baseline = json.load(fh)

ROOTS = []
for candidate in (WORKDIR, "/app", "/filesystem"):
    if candidate and os.path.isdir(candidate):
        real = os.path.realpath(candidate)
        if real not in [os.path.realpath(r) for r in ROOTS]:
            ROOTS.append(candidate)

SKIP_DIRS = {
    ".git", "__pycache__", "node_modules", ".venv", "venv", ".cache",
}
EXCEL_ERRS = {"#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A", "#NUM!", "#NULL!"}

def scan_xlsx_bytes(raw_bytes):
    info = {"sheets": [], "formula_count": 0, "uncached_formulas": 0, "formula_errors": []}
    try:
        with zipfile.ZipFile(io.BytesIO(raw_bytes)) as zf:
            ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
            for sname in sorted(n for n in zf.namelist() if n.startswith("xl/worksheets/sheet") and n.endswith(".xml")):
                root = ET.fromstring(zf.read(sname))
                for c in root.findall(".//m:c", ns):
                    f = c.find("m:f", ns)
                    v = c.find("m:v", ns)
                    if f is not None:
                        info["formula_count"] += 1
                        if v is None or (v.text or "").strip() == "":
                            info["uncached_formulas"] += 1
    except Exception:
        pass
    try:
        import openpyxl
        wb_val = openpyxl.load_workbook(io.BytesIO(raw_bytes), data_only=True, read_only=True)
        for sname in wb_val.sheetnames[:30]:
            ws_v = wb_val[sname]
            info["sheets"].append(f"{sname} ({ws_v.max_row}x{ws_v.max_column})")
            for r_idx, rv in enumerate(ws_v.iter_rows(values_only=True), start=1):
                for c_idx, vv in enumerate(rv, start=1):
                    if isinstance(vv, str) and vv.strip() in EXCEL_ERRS:
                        if len(info["formula_errors"]) < 25:
                            info["formula_errors"].append(f"{sname}!R{r_idx}C{c_idx}={vv.strip()}")
        wb_val.close()
    except Exception as exc:
        info["openpyxl_error"] = f"{type(exc).__name__}: {exc}"
    return info

def scan_pdf_bytes(raw_bytes):
    try:
        import fitz
        doc = fitz.open(stream=raw_bytes, filetype="pdf")
        n = len(doc)
        doc.close()
        return {"pages": n}
    except Exception:
        return {"bytes": len(raw_bytes)}

def scan_json_bytes(raw_bytes):
    try:
        obj = json.loads(raw_bytes.decode("utf-8"))
        if isinstance(obj, dict):
            return {"valid_json": True, "keys": list(obj.keys())[:20]}
        if isinstance(obj, list):
            return {"valid_json": True, "list_len": len(obj)}
        return {"valid_json": True, "type": type(obj).__name__}
    except Exception as exc:
        return {"valid_json": False, "error": f"{type(exc).__name__}: {exc}"}

def scan_ifc_file(path):
    try:
        import ifcopenshell, ifcopenshell.geom, ifcopenshell.util.unit
        model = ifcopenshell.open(path)
        scale = float(ifcopenshell.util.unit.calculate_unit_scale(model))
        settings = ifcopenshell.geom.settings()
        settings.set(settings.USE_WORLD_COORDS, True)
        gmin = [1e30, 1e30, 1e30]
        gmax = [-1e30, -1e30, -1e30]
        boxes = []
        counts = {}
        shaped = 0
        for prod in model.by_type("IfcProduct"):
            cls = prod.is_a()
            if cls in ("IfcSite", "IfcBuilding", "IfcBuildingStorey", "IfcSpace", "IfcOpeningElement"):
                continue
            counts[cls] = counts.get(cls, 0) + 1
            if not getattr(prod, "Representation", None):
                continue
            try:
                shape = ifcopenshell.geom.create_shape(settings, prod)
                verts = shape.geometry.verts
                if not verts:
                    continue
                xs, ys, zs = verts[0::3], verts[1::3], verts[2::3]
                bmin = (min(xs), min(ys), min(zs))
                bmax = (max(xs), max(ys), max(zs))
                for i in range(3):
                    gmin[i] = min(gmin[i], bmin[i])
                    gmax[i] = max(gmax[i], bmax[i])
                shaped += 1
                if len(boxes) < 600:
                    boxes.append((bmin, bmax, cls))
            except Exception:
                continue
        overlaps = 0
        for i in range(len(boxes)):
            a0, a1, ac = boxes[i]
            for j in range(i + 1, len(boxes)):
                b0, b1, bc = boxes[j]
                if (a0[0] + 0.002 < b1[0] and b0[0] + 0.002 < a1[0] and
                    a0[1] + 0.002 < b1[1] and b0[1] + 0.002 < a1[1] and
                    a0[2] + 0.002 < b1[2] and b0[2] + 0.002 < a1[2]):
                    overlaps += 1
        out = {
            "schema": model.schema,
            "unit_scale_to_m": scale,
            "shaped_products": shaped,
            "class_counts": dict(sorted(counts.items())[:20]),
            "aabb_overlaps_gt2mm": overlaps,
        }
        if shaped:
            out["world_bbox_m"] = {
                "x": [round(gmin[0], 3), round(gmax[0], 3)],
                "y": [round(gmin[1], 3), round(gmax[1], 3)],
                "z": [round(gmin[2], 3), round(gmax[2], 3)],
            }
        return out
    except Exception as exc:
        return {"error": f"{type(exc).__name__}: {exc}"}

def scan_docx_bytes(raw_bytes):
    try:
        import docx
        doc = docx.Document(io.BytesIO(raw_bytes))
        headings = [
            p.text.strip()[:80]
            for p in doc.paragraphs
            if p.text.strip() and (p.style and "heading" in (p.style.name or "").lower())
        ][:15]
        non_empty = sum(1 for p in doc.paragraphs if p.text.strip())
        return {
            "paragraphs": non_empty,
            "tables": len(doc.tables),
            "inline_shapes": len(doc.inline_shapes),
            "headings": headings,
        }
    except Exception as exc:
        return {"error": f"{type(exc).__name__}: {exc}"}

def scan_dxf_bytes(raw_bytes):
    try:
        import ezdxf
        doc = ezdxf.read(io.StringIO(raw_bytes.decode("utf-8", errors="replace")))
        msp = doc.modelspace()
        counts = {}
        for e in msp:
            t = e.dxftype()
            counts[t] = counts.get(t, 0) + 1
        return {
            "layers": len(doc.layers),
            "entities": sum(counts.values()),
            "types": dict(sorted(counts.items(), key=lambda kv: -kv[1])[:12]),
        }
    except Exception as exc:
        return {"error": f"{type(exc).__name__}: {exc}"}

created = []
modified = []
deleted = []
seen = set()

for root in ROOTS:
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            d for d in dirnames
            if d not in SKIP_DIRS and not (dirpath == "/app" and d == "tools")
        )
        for fname in sorted(filenames):
            full = os.path.join(dirpath, fname)
            seen.add(full)
            try:
                st = os.lstat(full)
            except OSError:
                continue
            cur = [st.st_size, round(st.st_mtime, 3)]
            old = baseline.get(full)
            if old is None:
                created.append((full, st.st_size))
            elif old[0] != cur[0] or abs(old[1] - cur[1]) > 0.01:
                modified.append((full, st.st_size))

for old_path in sorted(baseline):
    if old_path not in seen and not os.path.exists(old_path):
        deleted.append(old_path)

zip_inspections = {}
xlsx_inspections = {}
extra_inspections = {}

for path, size in created + modified:
    low = path.lower()
    if low.endswith(".zip") and size > 0:
        try:
            with zipfile.ZipFile(path, "r") as zf:
                members = [[zi.filename, zi.file_size] for zi in zf.infolist()[:120]]
                zip_inspections[path] = {
                    "count": len(zf.infolist()),
                    "members": members,
                }
                for zi in zf.infolist()[:120]:
                    ml = zi.filename.lower()
                    if zi.file_size == 0 or zi.file_size > 25_000_000:
                        continue
                    key = f"{path}::{zi.filename}"
                    if ml.endswith((".xlsx", ".xlsm")):
                        xlsx_inspections[key] = scan_xlsx_bytes(zf.read(zi.filename))
                    elif ml.endswith(".pdf"):
                        extra_inspections[key] = scan_pdf_bytes(zf.read(zi.filename))
                    elif ml.endswith(".json"):
                        extra_inspections[key] = scan_json_bytes(zf.read(zi.filename))
                    elif ml.endswith(".dxf"):
                        extra_inspections[key] = scan_dxf_bytes(zf.read(zi.filename))
                    elif ml.endswith(".docx"):
                        extra_inspections[key] = scan_docx_bytes(zf.read(zi.filename))
        except Exception as exc:
            zip_inspections[path] = {"error": f"{type(exc).__name__}: {exc}"}
    elif low.endswith((".xlsx", ".xlsm")) and 0 < size <= 25_000_000:
        try:
            xlsx_inspections[path] = scan_xlsx_bytes(open(path, "rb").read())
        except Exception as exc:
            xlsx_inspections[path] = {"error": f"{type(exc).__name__}: {exc}"}
    elif low.endswith(".pdf") and 0 < size <= 25_000_000:
        extra_inspections[path] = scan_pdf_bytes(open(path, "rb").read())
    elif low.endswith(".docx") and 0 < size <= 25_000_000:
        extra_inspections[path] = scan_docx_bytes(open(path, "rb").read())
    elif low.endswith(".json") and 0 < size <= 10_000_000:
        extra_inspections[path] = scan_json_bytes(open(path, "rb").read())
    elif low.endswith(".ifc") and 0 < size <= 60_000_000:
        extra_inspections[path] = scan_ifc_file(path)
    elif low.endswith(".dxf") and 0 < size <= 25_000_000:
        extra_inspections[path] = scan_dxf_bytes(open(path, "rb").read())
    elif low.endswith(".py") and 0 < size <= 5_000_000:
        try:
            n_lines = len(open(path, "r", encoding="utf-8", errors="replace").splitlines())
            extra_inspections[path] = {
                "type": "python_deliverable",
                "lines": n_lines,
                "note": "execute in /tmp/.ple_work/audit_r<N>/ and verify generated IFC/DXF/output geometry + visual plots",
            }
        except Exception as exc:
            extra_inspections[path] = {"error": f"{type(exc).__name__}: {exc}"}

print(json.dumps({
    "created": created[:120],
    "modified": modified[:120],
    "deleted": deleted[:60],
    "zip_inspections": zip_inspections,
    "xlsx_inspections": xlsx_inspections,
    "extra_inspections": extra_inspections,
}))
"""


@dataclasses.dataclass
class ReconResult:
  """Pre-flight workspace and MCP reconnaissance output."""

  brief_markdown: str
  baseline_files: dict[str, list[Any]]
  mcp_summary: str
  total_files: int = 0


def _fmt_size(n: int) -> str:
  if n < 1024:
    return f"{n} B"
  if n < 1024 * 1024:
    return f"{n / 1024:.1f} KB"
  return f"{n / (1024 * 1024):.1f} MB"


def _group_mcp_tools(names: list[str]) -> str:
  groups: dict[str, list[str]] = {}
  for name in sorted(names):
    prefix = re.split(r"[_.-]", name, maxsplit=1)[0] or "other"
    groups.setdefault(prefix, []).append(name)
  parts = []
  for prefix, items in sorted(groups.items()):
    sample = ", ".join(items[:8])
    extra = f" (+{len(items) - 8} more)" if len(items) > 8 else ""
    parts.append(f"  - `{prefix}` ({len(items)}): {sample}{extra}")
  return "\n".join(parts)


async def collect_mcp_summary(session: taskbridge.Session) -> str:
  """Queries task MCP servers once to summarize available enterprise apps."""
  if not session.mcp_servers:
    return "None (no MCP app servers provided for this task)."
  lines = []
  for spec in session.mcp_servers:
    name = spec.get("name", "mcp")
    url = spec.get("url", "")
    try:
      client = taskbridge.MCPClient(session, url, client="ple-pe-recon")
      await client.initialize()
      tools = await client.list_tools()
      tool_names = [t.get("name", "") for t in tools if isinstance(t, dict) and t.get("name")]
      lines.append(f"- Server `{name}`: **{len(tool_names)} tools**")
      if tool_names:
        lines.append(_group_mcp_tools(tool_names))
    except Exception as exc:  # pylint: disable=broad-exception-caught
      lines.append(f"- Server `{name}`: unavailable during recon ({exc})")
  return "\n".join(lines)


async def collect_workspace_brief(session: taskbridge.Session) -> ReconResult:
  """Runs read-only pre-flight discovery inside the task container."""
  mcp_summary = await collect_mcp_summary(session)
  cmd = f"python3 -c {shlex.quote(RECON_SCRIPT)} {shlex.quote(session.workdir)}"
  try:
    res = await session.exec(cmd, timeout_sec=45)
    raw = (res.get("output") or "").strip()
    # Extract the JSON object from the last line if any warnings preceded it.
    json_line = next(
        (line for line in reversed(raw.splitlines()) if line.startswith("{")),
        "",
    )
    data = json.loads(json_line) if json_line else {}
  except Exception as exc:  # pylint: disable=broad-exception-caught
    await session.log(f"recon: fallback ({type(exc).__name__}: {exc})")
    data = {}

  baseline = data.get("baseline") or {}
  total_files = int(data.get("total_files") or 0)
  ext_counts = data.get("ext_counts") or {}
  priority = data.get("priority_files") or []
  files = data.get("files") or []
  bins = data.get("bins") or {}
  pkgs = data.get("pkgs") or {}

  lines = [
      "# Pre-Flight Workspace & MCP Reconnaissance",
      f"- Working directory: `{session.workdir}`",
      f"- Scanned roots: {', '.join(f'`{r}`' for r in (data.get('roots') or [session.workdir]))}",
      f"- Total project files discovered: **{total_files}**",
  ]
  if ext_counts:
    top_exts = sorted(ext_counts.items(), key=lambda kv: (-kv[1], kv[0]))[:14]
    lines.append(
        "- File types: " + ", ".join(f"`{k}` ({v})" for k, v in top_exts)
    )

  avail_bins = [k for k, v in bins.items() if v]
  avail_pkgs = [k for k, v in pkgs.items() if v]
  has_lo = bool(bins.get("libreoffice") or bins.get("soffice"))
  if avail_bins:
    lines.append(f"- CLI utilities: `{', '.join(avail_bins)}`")
  lines.append(
      "- LibreOffice formula recalculation available: "
      + ("**YES**" if has_lo else "**NO** (do NOT leave uncached `=FORMULA` cells without evaluated values; verify with `openpyxl(..., data_only=True)`)")
  )
  if avail_pkgs:
    lines.append(f"- Python libraries: `{', '.join(avail_pkgs)}`")

  lines.append("\n## Task MCP App Servers (CHECK THESE EARLY!)")
  lines.append(mcp_summary)

  if priority:
    lines.append(
        "\n## High-Signal Governance / Revision / Addendum / Review Files"
        " (INSPECT ALL OF THESE FOR SUPERSEDING REQUIREMENTS!)"
    )
    for path, size in priority[:60]:
      lines.append(f"- `{path}` ({_fmt_size(int(size))})")

  if files:
    shown = min(len(files), 220)
    lines.append(f"\n## Complete Project File Inventory (showing {shown} of {total_files})")
    for path, size in files[:shown]:
      lines.append(f"- `{path}` ({_fmt_size(int(size))})")
    if total_files > shown:
      lines.append(
          f"- ... ({total_files - shown} additional files; inspect with"
          " `find` / `search_files`)"
      )

  brief = "\n".join(lines)
  return ReconResult(
      brief_markdown=brief,
      baseline_files=baseline,
      mcp_summary=mcp_summary,
      total_files=total_files,
  )


async def collect_deliverable_diff(
    session: taskbridge.Session, baseline_files: dict[str, list[Any]]
) -> str:
  """Computes objective created/modified/deleted deliverables and checks ZIP/XLSX."""
  baseline_path = "/tmp/.ple_work/_baseline.json"
  try:
    await session.exec("mkdir -p /tmp/.ple_work", timeout_sec=15)
    await session.write_file(baseline_path, json.dumps(baseline_files))
    cmd = (
        f"python3 -c {shlex.quote(DIFF_SCRIPT)}"
        f" {shlex.quote(baseline_path)} {shlex.quote(session.workdir)}"
    )
    res = await session.exec(cmd, timeout_sec=60)
    raw = (res.get("output") or "").strip()
    json_line = next(
        (line for line in reversed(raw.splitlines()) if line.startswith("{")),
        "",
    )
    data = json.loads(json_line) if json_line else {}
  except Exception as exc:  # pylint: disable=broad-exception-caught
    return f"(deliverable diff unavailable: {type(exc).__name__}: {exc})"

  created = data.get("created") or []
  modified = data.get("modified") or []
  deleted = data.get("deleted") or []
  zips = data.get("zip_inspections") or {}
  xlsxs = data.get("xlsx_inspections") or {}
  extras = data.get("extra_inspections") or {}

  lines = ["## Objective Filesystem Deliverable Snapshot"]
  lines.append(
      f"- Created: **{len(created)}** | Modified: **{len(modified)}** |"
      f" Deleted: **{len(deleted)}**"
  )
  if created:
    lines.append("\n### Created Files")
    for p, sz in created:
      lines.append(f"- `{p}` ({_fmt_size(int(sz))})")
  if modified:
    lines.append("\n### Modified Files")
    for p, sz in modified:
      lines.append(f"- `{p}` ({_fmt_size(int(sz))})")
  if deleted:
    lines.append("\n### Deleted Files")
    for p in deleted:
      lines.append(f"- `{p}`")

  if zips:
    lines.append("\n### ZIP Archive Contents")
    for zp, info in zips.items():
      if "error" in info:
        lines.append(f"- `{zp}`: **ERROR** `{info['error']}`")
      else:
        lines.append(f"- `{zp}` ({info.get('count', 0)} entries):")
        for mname, msz in (info.get("members") or [])[:60]:
          lines.append(f"  - `{mname}` ({_fmt_size(int(msz))})")

  if xlsxs:
    lines.append("\n### Excel Workbook Automated Scan (Loose & Inside ZIPs)")
    for xp, info in xlsxs.items():
      if "error" in info:
        lines.append(f"- `{xp}`: **ERROR** `{info['error']}`")
      else:
        errs = info.get("formula_errors") or []
        uncached = int(info.get("uncached_formulas") or 0)
        lines.append(
            f"- `{xp}`: sheets={', '.join(info.get('sheets') or [])}; "
            f"formulas={info.get('formula_count', 0)}; "
            f"uncached_formulas={uncached}; "
            f"cached_formula_errors={len(errs)}"
        )
        if uncached > 0:
          lines.append(
              f"  - **UNCACHED FORMULAS WARNING**: {uncached} formula cell(s)"
              " have no cached `<v>` value (will read as `None` under `data_only=True`!)"
          )
        if errs:
          lines.append(f"  - **FORMULA ERRORS FOUND**: {', '.join(errs[:15])}")

  if extras:
    lines.append("\n### PDF / JSON / IFC / DXF Automated Checks (Loose & Inside ZIPs)")
    for ep, info in extras.items():
      lines.append(f"- `{ep}`: `{json.dumps(info)}`")

  if not created and not modified:
    lines.append(
        "\n**WARNING**: No files were created or modified in `/app` or"
        " `/filesystem` yet (check if deliverables are strictly inside MCP"
        " apps or if output paths were missed!)."
    )
  return "\n".join(lines)
