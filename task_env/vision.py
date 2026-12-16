# Copyright 2026 PLE-PE-Hermes Contributors
# Licensed under the Apache License, Version 2.0

"""Task-container multimodal vision and document rendering tools for Hermes.

Allows the agent to visually inspect images (`.png`, `.jpg`, `.jpeg`, `.webp`,
`.gif`) and rendered pages of engineering documents (`.pdf`, `.docx`, `.xlsx`,
`.pptx`, `.dxf`) residing inside the remote task container.

Every visual query calls the EXACT declared submission model (`PLE_VISION_MODEL`
at `PLE_VISION_BASE_URL` via OpenAI Chat Completions multimodal `image_url`),
preserving strict single-model compliance and egress-proxy compatibility, and
records token usage to `PLE_VISION_USAGE_LOG` for `serve.py` to report.
"""

from __future__ import annotations

import base64
import json
import os
import posixpath
import shlex
import threading
from typing import Any
import urllib.request
import uuid

_RELAY_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
_USAGE_LOCK = threading.Lock()

MAX_IMAGE_BYTES = 4_500_000
MAX_PAGES_PER_CALL = 4

IMAGE_MAGIC = {
    b"\x89PNG": "image/png",
    b"\xff\xd8\xff": "image/jpeg",
    b"GIF8": "image/gif",
    b"RIFF": "image/webp",
}

VISION_SYSTEM_PROMPT = """\
You are a precision technical engineering vision analyst inspecting an
engineering drawing, schematic, markup, document page, or CAD plot.
Rules:
- Transcribe exact dimensions, elevations, gridlines, equipment tags, cable
  sizes, callouts, notes, legends, revision clouds, dates, and table values
  verbatim — preserve units exactly (ft, in, mm, m, kips, psf, kVA, A, GPM).
- If any region is too small or blurry to read with 100% certainty, DO NOT
  GUESS; explicitly state that it is unreadable and give normalized crop
  coordinates [x0, y0, x1, y1] (0.0 to 1.0) so the engineer can zoom in.
- When reviewing a generated deliverable (PDF/DOCX/XLSX/plot), explicitly flag
  any layout overlap, clipped tables, truncated text, unreadable axes, missing
  figures, or formatting defects.
"""

RENDER_HELPER = r"""
import json, os, shutil, subprocess, sys

src = sys.argv[1]
pages_spec = sys.argv[2]
dpi = int(sys.argv[3])
out_dir = sys.argv[4]
crop_json = sys.argv[5]
os.makedirs(out_dir, exist_ok=True)

if not os.path.isfile(src):
    print(json.dumps({"error": f"file not found: {src}"}))
    sys.exit(0)

def parse_pages(spec, total):
    if not spec or spec.strip().lower() == "all":
        return list(range(1, min(total, 4) + 1))
    chosen = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            lo, hi = max(1, int(a)), min(total, int(b))
            chosen.extend(range(lo, hi + 1))
        else:
            p = int(part)
            if 1 <= p <= total:
                chosen.append(p)
    dedup = []
    for p in chosen:
        if p not in dedup:
            dedup.append(p)
    return dedup[:4]

ext = os.path.splitext(src)[1].lower()
pdf_path = src
rendered = []
total_pages = 1

if ext in (".docx", ".doc", ".xlsx", ".xlsm", ".xls", ".pptx", ".ppt", ".odt", ".ods"):
    soffice = shutil.which("libreoffice") or shutil.which("soffice")
    if not soffice:
        print(json.dumps({"error": f"libreoffice/soffice not installed to render {ext}"}))
        sys.exit(0)
    cmd = [soffice, "--headless", "--convert-to", "pdf", "--outdir", out_dir, src]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    base = os.path.splitext(os.path.basename(src))[0] + ".pdf"
    pdf_path = os.path.join(out_dir, base)
    if not os.path.isfile(pdf_path):
        print(json.dumps({"error": f"libreoffice conversion failed: {r.stderr[:400]}"}))
        sys.exit(0)
    ext = ".pdf"

if ext == ".pdf":
    try:
        import fitz
        doc = fitz.open(pdf_path)
        total_pages = len(doc)
        pages = parse_pages(pages_spec, total_pages)
        zoom = dpi / 72.0
        mat = fitz.Matrix(zoom, zoom)
        for p in pages:
            pix = doc[p - 1].get_pixmap(matrix=mat, alpha=False)
            out_png = os.path.join(out_dir, f"page_{p}.png")
            pix.save(out_png)
            rendered.append({"page": p, "path": out_png})
        doc.close()
    except Exception as fitz_err:
        pdftoppm = shutil.which("pdftoppm")
        pdfinfo = shutil.which("pdfinfo")
        if not pdftoppm:
            print(json.dumps({"error": f"fitz failed ({fitz_err}) and pdftoppm missing"}))
            sys.exit(0)
        if pdfinfo:
            info = subprocess.run([pdfinfo, pdf_path], capture_output=True, text=True, timeout=30)
            for line in info.stdout.splitlines():
                if line.lower().startswith("pages:"):
                    total_pages = int(line.split(":", 1)[1].strip())
                    break
        else:
            total_pages = 200
        pages = parse_pages(pages_spec, total_pages)
        for p in pages:
            prefix = os.path.join(out_dir, f"ppm_{p}")
            subprocess.run(
                [pdftoppm, "-png", "-r", str(dpi), "-f", str(p), "-l", str(p), pdf_path, prefix],
                capture_output=True, text=True, timeout=90, check=False,
            )
            candidates = sorted(
                f for f in os.listdir(out_dir) if f.startswith(f"ppm_{p}") and f.endswith(".png")
            )
            if candidates:
                rendered.append({"page": p, "path": os.path.join(out_dir, candidates[0])})
elif ext == ".dxf":
    try:
        import ezdxf
        from ezdxf.addons.drawing import RenderContext, Frontend
        from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        doc = ezdxf.readfile(src)
        msp = doc.modelspace()
        fig = plt.figure(figsize=(14, 10), dpi=dpi)
        ax = fig.add_axes([0, 0, 1, 1])
        ctx = RenderContext(doc)
        out = MatplotlibBackend(ax)
        Frontend(ctx, out).draw_layout(msp, finalize=True)
        out_png = os.path.join(out_dir, "dxf_page_1.png")
        fig.savefig(out_png, dpi=dpi, facecolor="white")
        plt.close(fig)
        rendered.append({"page": 1, "path": out_png})
    except Exception as exc:
        print(json.dumps({"error": f"dxf render failed: {type(exc).__name__}: {exc}"}))
        sys.exit(0)
else:
    print(json.dumps({"error": f"unsupported document extension: {ext}"}))
    sys.exit(0)

crop = json.loads(crop_json) if crop_json else None
if rendered:
    try:
        from PIL import Image
        for item in rendered:
            im = Image.open(item["path"])
            w, h = im.size
            if crop and len(crop) == 4:
                x0, y0, x1, y1 = [max(0.0, min(1.0, float(v))) for v in crop]
                if x1 > x0 and y1 > y0:
                    im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
                    im.save(item["path"])
            # Downscale gracefully if oversized
            if os.path.getsize(item["path"]) > 4_000_000:
                im.thumbnail((2400, 2400))
                im.save(item["path"], format="PNG", optimize=True)
            item["size"] = os.path.getsize(item["path"])
            item["dims"] = list(im.size)
    except Exception:
        for item in rendered:
            item["size"] = os.path.getsize(item["path"])

print(json.dumps({"total_pages": total_pages, "rendered": rendered}))
"""

CROP_HELPER = r"""
import json, os, sys
from PIL import Image

src, out_path, crop_json = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(os.path.dirname(out_path), exist_ok=True)
im = Image.open(src)
w, h = im.size
crop = json.loads(crop_json) if crop_json else None
if crop and len(crop) == 4:
    x0, y0, x1, y1 = [max(0.0, min(1.0, float(v))) for v in crop]
    if x1 > x0 and y1 > y0:
        im = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
if im.mode not in ("RGB", "RGBA"):
    im = im.convert("RGB")
im.save(out_path, format="PNG", optimize=True)
if os.path.getsize(out_path) > 4_000_000:
    im.thumbnail((2400, 2400))
    im.save(out_path, format="PNG", optimize=True)
print(json.dumps({"path": out_path, "size": os.path.getsize(out_path), "dims": list(im.size)}))
"""


def _relay_post(route: str, fields: dict[str, Any], timeout: float = 180) -> dict[str, Any]:
  url = f"{os.environ['TASK_RELAY_URL']}/{route}"
  req = urllib.request.Request(
      url,
      data=json.dumps(fields).encode(),
      method="POST",
      headers={"Content-Type": "application/json"},
  )
  with _RELAY_OPENER.open(req, timeout=timeout) as resp:
    return json.loads(resp.read())


def _resolve_path(path: str) -> str:
  workdir = os.environ.get("TASK_WORKDIR") or "/app"
  return posixpath.normpath(
      path if path.startswith("/") else posixpath.join(workdir, path)
  )


def _detect_mime(data: bytes) -> str | None:
  for magic, mime in IMAGE_MAGIC.items():
    if data.startswith(magic):
      if mime == "image/webp" and data[8:12] != b"WEBP":
        continue
      return mime
  return None


def _read_container_bytes(path: str) -> bytes:
  res = _relay_post("read_file", {"path": path}, timeout=120)
  if not res.get("ok"):
    raise ValueError(res.get("error") or f"could not read {path}")
  if res.get("truncated"):
    raise ValueError(f"{path} is over 10 MB; downscale or crop it first")
  return base64.b64decode(res["content_b64"])


def _record_usage(usage: Any) -> None:
  log_path = os.environ.get("PLE_VISION_USAGE_LOG")
  if not log_path or usage is None:
    return
  details = getattr(usage, "prompt_tokens_details", None)
  entry = {
      "input_tokens": int(getattr(usage, "prompt_tokens", 0) or 0),
      "output_tokens": int(getattr(usage, "completion_tokens", 0) or 0),
      "cache_read_tokens": int(getattr(details, "cached_tokens", 0) or 0),
  }
  with _USAGE_LOCK:
    with open(log_path, "a", encoding="utf-8") as fh:
      fh.write(json.dumps(entry) + "\n")


def _call_vision_model(
    images: list[tuple[str, str, bytes]], question: str
) -> str:
  """Calls the declared submission model via OpenAI-compatible multimodal API."""
  import openai  # pylint: disable=g-import-not-at-top

  base_url = os.environ.get("PLE_VISION_BASE_URL") or os.environ.get("MODEL_BASE_URL")
  api_key = os.environ.get("PLE_VISION_API_KEY") or os.environ.get("TASK_MODEL_API_KEY") or "none"
  model = os.environ.get("PLE_VISION_MODEL") or os.environ.get("MODEL_NAME")
  if not base_url or not model:
    return "error: vision model endpoint is not configured"

  content: list[dict[str, Any]] = [
      {
          "type": "text",
          "text": (
              f"Inspection request:\n{question}\n\n"
              f"Attached images ({len(images)}): "
              + ", ".join(label for label, _, _ in images)
          ),
      }
  ]
  for label, mime, raw in images:
    b64 = base64.b64encode(raw).decode("ascii")
    content.append({"type": "text", "text": f"--- {label} ---"})
    content.append({
        "type": "image_url",
        "image_url": {"url": f"data:{mime};base64,{b64}", "detail": "high"},
    })

  # Omit temperature/top_p so Claude Opus 5.5 and Gemini 4 both accept the call.
  client = openai.OpenAI(
      base_url=base_url, api_key=api_key, timeout=600, max_retries=3
  )
  effort = os.environ.get("PLE_VISION_EFFORT") or "medium"
  kwargs: dict[str, Any] = {
      "model": model,
      "messages": [
          {"role": "system", "content": VISION_SYSTEM_PROMPT},
          {"role": "user", "content": content},
      ],
      "max_completion_tokens": 8192,
  }
  if any(k in model.lower() for k in ("gemini-4", "gemini-3", "claude", "glm", "gpt-oss")):
    kwargs["reasoning_effort"] = effort
  try:
    reply = client.chat.completions.create(**kwargs)
  except openai.APIStatusError as exc:
    # Retry once without reasoning_effort / with max_tokens if endpoint dislikes it
    if exc.status_code == 400:
      kwargs.pop("reasoning_effort", None)
      if "max_completion_tokens" in str(exc):
        kwargs["max_tokens"] = kwargs.pop("max_completion_tokens")
      reply = client.chat.completions.create(**kwargs)
    else:
      raise
  _record_usage(getattr(reply, "usage", None))
  text = (reply.choices[0].message.content or "").strip() if reply.choices else ""
  return text or "(vision model returned empty response)"


def handle_inspect_image(args: dict[str, Any], **_kwargs: Any) -> str:
  """Hermes plugin tool handler: inspects an image inside the task container."""
  path = str(args.get("path") or "").strip()
  question = str(args.get("question") or "Describe all engineering details, dimensions, labels, and notes accurately.").strip()
  crop = args.get("crop")
  if not path:
    return json.dumps({"error": "path is required"})
  resolved = _resolve_path(path)
  target = resolved
  if crop is not None:
    if not (isinstance(crop, list) and len(crop) == 4):
      return json.dumps({"error": "crop must be [x0, y0, x1, y1] normalized between 0.0 and 1.0"})
    out_png = f"/tmp/.ple_work/renders/crop_{uuid.uuid4().hex[:10]}.png"
    cmd = (
        f"python3 -c {shlex.quote(CROP_HELPER)}"
        f" {shlex.quote(resolved)} {shlex.quote(out_png)} {shlex.quote(json.dumps(crop))}"
    )
    res = _relay_post("exec", {"command": cmd, "timeout_sec": 60}, timeout=120)
    if not res.get("ok", True) or res.get("exit_code") != 0:
      return json.dumps({"error": f"crop failed: {res.get('output') or res.get('error')}"})
    target = out_png

  try:
    raw = _read_container_bytes(target)
  except ValueError as exc:
    return json.dumps({"error": str(exc)})

  mime = _detect_mime(raw)
  if not mime:
    return json.dumps({
        "error": (
            f"{resolved} is not a PNG/JPEG/GIF/WEBP image; use"
            " inspect_document_pages for PDF/DOCX/XLSX/DXF files"
        )
    })

  if len(raw) > MAX_IMAGE_BYTES and crop is None:
    # Auto-downscale into /tmp/.ple_work/renders/
    out_png = f"/tmp/.ple_work/renders/scale_{uuid.uuid4().hex[:10]}.png"
    cmd = (
        f"python3 -c {shlex.quote(CROP_HELPER)}"
        f" {shlex.quote(resolved)} {shlex.quote(out_png)} ''"
    )
    res = _relay_post("exec", {"command": cmd, "timeout_sec": 60}, timeout=120)
    if res.get("ok", True) and res.get("exit_code") == 0:
      raw = _read_container_bytes(out_png)
      mime = _detect_mime(raw) or "image/png"

  label = f"{resolved}" + (f" crop={crop}" if crop else "")
  try:
    answer = _call_vision_model([(label, mime, raw)], question)
    return answer
  except Exception as exc:  # pylint: disable=broad-exception-caught
    return json.dumps({"error": f"vision inspection failed: {type(exc).__name__}: {exc}"})


def handle_inspect_document_pages(args: dict[str, Any], **_kwargs: Any) -> str:
  """Hermes plugin tool handler: renders & visually inspects PDF/Office/DXF pages."""
  path = str(args.get("path") or "").strip()
  pages = str(args.get("pages") or "1").strip()
  question = str(args.get("question") or "Transcribe all key engineering details, dimensions, tables, callouts, and check visual quality.").strip()
  dpi = int(args.get("dpi") or 200)
  dpi = max(72, min(dpi, 350))
  crop = args.get("crop")
  if not path:
    return json.dumps({"error": "path is required"})
  resolved = _resolve_path(path)
  out_dir = f"/tmp/.ple_work/renders/doc_{uuid.uuid4().hex[:10]}"
  crop_arg = json.dumps(crop) if (isinstance(crop, list) and len(crop) == 4) else ""
  cmd = (
      f"python3 -c {shlex.quote(RENDER_HELPER)}"
      f" {shlex.quote(resolved)} {shlex.quote(pages)} {dpi}"
      f" {shlex.quote(out_dir)} {shlex.quote(crop_arg)}"
  )
  res = _relay_post("exec", {"command": cmd, "timeout_sec": 180}, timeout=240)
  if not res.get("ok", True):
    return json.dumps({"error": f"render exec failed: {res.get('error')}"})
  raw_out = (res.get("output") or "").strip()
  json_line = next(
      (line for line in reversed(raw_out.splitlines()) if line.startswith("{")),
      "",
  )
  if not json_line:
    return json.dumps({"error": f"render failed: {raw_out[:600]}"})
  info = json.loads(json_line)
  if "error" in info:
    return json.dumps(info)
  rendered = info.get("rendered") or []
  if not rendered:
    return json.dumps({"error": f"no pages rendered for {resolved} (pages={pages}, total={info.get('total_pages')})"})

  images: list[tuple[str, str, bytes]] = []
  for item in rendered[:MAX_PAGES_PER_CALL]:
    try:
      data = _read_container_bytes(item["path"])
      mime = _detect_mime(data) or "image/png"
      label = f"{resolved} page {item['page']}/{info.get('total_pages')}" + (
          f" crop={crop}" if crop else ""
      )
      images.append((label, mime, data))
    except ValueError as exc:
      return json.dumps({"error": f"failed reading rendered page {item['page']}: {exc}"})

  try:
    answer = _call_vision_model(images, question)
    header = (
        f"[Document: {resolved} | Total pages: {info.get('total_pages')} | "
        f"Inspected pages: {[i['page'] for i in rendered[:MAX_PAGES_PER_CALL]]} at {dpi} DPI]\n\n"
    )
    return header + answer
  except Exception as exc:  # pylint: disable=broad-exception-caught
    return json.dumps({"error": f"vision inspection failed: {type(exc).__name__}: {exc}"})


INSPECT_IMAGE_SCHEMA = {
    "name": "inspect_image",
    "description": (
        "Visually inspect an image file (PNG, JPEG, WEBP, GIF) inside the task"
        " container using the multimodal vision model. Supports optional"
        " normalized crop [x0, y0, x1, y1] (0.0-1.0) to zoom into dense title"
        " blocks, dimensions, tables, schematics, or revision markups."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Path to the image file inside the task container.",
            },
            "question": {
                "type": "string",
                "description": (
                    "Specific engineering questions, callouts, dimensions, or"
                    " QA checks to inspect in the image."
                ),
            },
            "crop": {
                "type": "array",
                "items": {"type": "number"},
                "description": (
                    "Optional normalized zoom box [x0, y0, x1, y1] with values"
                    " in [0.0, 1.0], e.g. [0.5, 0.5, 1.0, 1.0] for bottom-right."
                ),
            },
        },
        "required": ["path", "question"],
    },
}

INSPECT_DOCUMENT_PAGES_SCHEMA = {
    "name": "inspect_document_pages",
    "description": (
        "Render up to 4 pages of a PDF, DOCX, XLSX, PPTX, or DXF file inside"
        " the task container to high-DPI PNG images and visually inspect them"
        " with the multimodal vision model. Use this to read engineering"
        " drawings, floor plans, single-line diagrams, markups, and to visually"
        " QA your own generated PDF/DOCX/XLSX deliverables."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "path": {
                "type": "string",
                "description": "Path to the PDF, DOCX, XLSX, PPTX, or DXF file in the task container.",
            },
            "pages": {
                "type": "string",
                "description": "1-based page selection (max 4 pages per call), e.g. '1', '1-3', or '2,5,7'.",
            },
            "question": {
                "type": "string",
                "description": "Specific engineering details, dimensions, tables, or layout checks to inspect.",
            },
            "dpi": {
                "type": "integer",
                "description": "Render resolution in DPI (default 200; use 250-300 for dense CAD drawings).",
            },
            "crop": {
                "type": "array",
                "items": {"type": "number"},
                "description": "Optional normalized zoom box [x0, y0, x1, y1] in [0.0, 1.0].",
            },
        },
        "required": ["path", "question"],
    },
}
