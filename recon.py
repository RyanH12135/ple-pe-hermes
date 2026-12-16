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
import json, os, sys, zipfile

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
        except Exception as exc:
            zip_inspections[path] = {"error": f"{type(exc).__name__}: {exc}"}
    elif low.endswith((".xlsx", ".xlsm")) and size > 0:
        try:
            import openpyxl
            wb_val = openpyxl.load_workbook(path, data_only=True, read_only=True)
            wb_frm = openpyxl.load_workbook(path, data_only=False, read_only=True)
            sheets = []
            errors = []
            formula_count = 0
            for sname in wb_val.sheetnames[:30]:
                ws_v = wb_val[sname]
                ws_f = wb_frm[sname]
                sheets.append(f"{sname} ({ws_v.max_row}x{ws_v.max_column})")
                for r_idx, (rv, rf) in enumerate(
                    zip(ws_v.iter_rows(values_only=True), ws_f.iter_rows(values_only=True)),
                    start=1,
                ):
                    for c_idx, (vv, vf) in enumerate(zip(rv, rf), start=1):
                        if isinstance(vf, str) and vf.startswith("="):
                            formula_count += 1
                        if isinstance(vv, str) and vv.strip() in EXCEL_ERRS:
                            if len(errors) < 25:
                                errors.append(f"{sname}!R{r_idx}C{c_idx}={vv.strip()}")
            wb_val.close()
            wb_frm.close()
            xlsx_inspections[path] = {
                "sheets": sheets,
                "formula_count": formula_count,
                "formula_errors": errors,
            }
        except Exception as exc:
            xlsx_inspections[path] = {"error": f"{type(exc).__name__}: {exc}"}

print(json.dumps({
    "created": created[:120],
    "modified": modified[:120],
    "deleted": deleted[:60],
    "zip_inspections": zip_inspections,
    "xlsx_inspections": xlsx_inspections,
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
  if avail_bins:
    lines.append(f"- CLI utilities: `{', '.join(avail_bins)}`")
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
    shown = min(len(files), 140)
    lines.append(f"\n## Project File Tree (showing {shown} of {total_files})")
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
    lines.append("\n### Excel Workbook Automated Scan")
    for xp, info in xlsxs.items():
      if "error" in info:
        lines.append(f"- `{xp}`: **ERROR** `{info['error']}`")
      else:
        errs = info.get("formula_errors") or []
        lines.append(
            f"- `{xp}`: sheets={', '.join(info.get('sheets') or [])}; "
            f"formulas={info.get('formula_count', 0)}; "
            f"cached_formula_errors={len(errs)}"
        )
        if errs:
          lines.append(f"  - **FORMULA ERRORS FOUND**: {', '.join(errs[:15])}")

  if not created and not modified:
    lines.append(
        "\n**WARNING**: No files were created or modified in `/app` or"
        " `/filesystem` yet (check if deliverables are strictly inside MCP"
        " apps or if output paths were missed!)."
    )
  return "\n".join(lines)
