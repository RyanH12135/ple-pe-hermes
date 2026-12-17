# Copyright 2026 Google LLC & PLE-PE-Hermes Contributors
# Licensed under the Apache License, Version 2.0

"""Hermes plugin providing:
1. Task-container terminal backend (`task`) routed through `taskbridge.Relay`.
2. Task-container multimodal vision tools (`inspect_image`, `inspect_document_pages`)
   under toolset `ple_vision` (enabled when `PLE_ENABLE_VISION=1`).
3. Phase-specific PE system prompt section injected via
   `ctx.register_system_prompt_section(...)` from `PLE_PHASE_PROMPT_FILE`.
"""

from __future__ import annotations

import base64
import json
import os
import pathlib
import shlex
import sys
from typing import Any
import urllib.request
import uuid

from agent.terminal_env_provider import TerminalEnvironmentProvider
from tools.environments.base import BaseEnvironment
from tools.environments.base_output import _ThreadedProcessHandle

# Ensure taskbridge.py (in submission root) and sibling vision.py are importable.
_PLUGIN_DIR = pathlib.Path(__file__).resolve().parent
if str(_PLUGIN_DIR) not in sys.path:
  sys.path.append(str(_PLUGIN_DIR))
sys.path.append(
    os.environ.get("TASKBRIDGE_DIR") or str(_PLUGIN_DIR.parent)
)
import taskbridge  # pylint: disable=g-import-not-at-top,g-bad-import-order
import vision as ple_vision  # pylint: disable=g-import-not-at-top,g-bad-import-order

# Inline output limit fits exec's 100 KB cut even with invalid UTF-8 bytes.
INLINE_BYTES = 33_000
ARG_BYTES = 100_000
LARGE = "__task_output_in_file__"
_OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def _post(route: str, fields: dict[str, Any], timeout: float) -> dict[str, Any]:
  request = urllib.request.Request(
      f"{os.environ['TASK_RELAY_URL']}/{route}",
      data=json.dumps(fields).encode(),
      method="POST",
      headers={"Content-Type": "application/json"},
  )
  with _OPENER.open(request, timeout=timeout) as response:
    return json.loads(response.read())


def _upload(path: str, data: bytes) -> None:
  for start in range(0, max(len(data), 1), taskbridge.WRITE_CHUNK):
    done = _post(
        "write_file",
        {
            "path": path,
            "append": start > 0,
            "content_b64": (
                base64.b64encode(
                    data[start : start + taskbridge.WRITE_CHUNK]
                ).decode()
            ),
        },
        120,
    )
    if not done.get("ok"):
      raise OSError(done.get("error"))


def _run(
    command: str, stdin: bytes | None, timeout: int, login: bool
) -> tuple[str, int]:
  tag = uuid.uuid4().hex
  out, inp, src = (
      f"/tmp/.task-out-{tag}",
      f"/tmp/.task-in-{tag}",
      f"/tmp/.task-cmd-{tag}",
  )
  shell = "bash -l" if login else "bash"
  try:
    call = f"{shell} -c {shlex.quote(command)}"
    if len(call.encode("utf-8", "surrogateescape")) > ARG_BYTES:
      _upload(src, command.encode("utf-8", "surrogateescape"))
      call = f"{shell} {src}"
    if stdin is not None:
      _upload(inp, stdin)
      call += f" < {inp}"
    script = (
        f"{call} > {out} 2>&1; status=$?; rm -f {inp} {src}; if [ ! -f {out} ];"
        " then "
        f"echo '[the output could not be kept in {out}: is /tmp full or"
        " read-only?]'; "
        f'elif [ "$(stat -c %s {out} 2>/dev/null || echo 0)" -le {INLINE_BYTES}'
        f" ]; then cat {out}; "
        f"rm -f {out}; else echo {LARGE}; fi; exit $status"
    )
    result = _post(
        "exec", {"command": script, "timeout_sec": timeout}, timeout + 60
    )
    if not result.get("ok", True):
      return f"error: {result.get('error')}", 1
    output = result.get("output") or ""
    if output.strip() == LARGE or result.get("timed_out"):
      got = _post("read_file", {"path": out}, 120)
      if got.get("ok"):
        output = base64.b64decode(got["content_b64"]).decode("utf-8", "replace")
        if got.get("truncated"):
          output += (
              f"\n[output cut: {got.get('size')} bytes in all, the first 10 MB"
              " shown]"
          )
      elif output.strip() == LARGE:
        output = (
            "[the output was too long to show inline and could not be read"
            f" back: {got.get('error')}]"
        )
      _post(
          "exec", {"command": f"rm -f {out} {inp} {src}", "timeout_sec": 30}, 90
      )
    return output, int(result.get("exit_code", 1))
  except Exception as exc:  # pylint: disable=broad-exception-caught
    return f"the task container could not be reached: {exc}", 1


class TaskEnvironment(BaseEnvironment):
  """Hermes terminal environment backed by the task container relay."""

  def __init__(self, cwd: str, timeout: int):
    super().__init__(cwd=cwd, timeout=timeout)
    self.init_session()

  def _run_bash(self, cmd_string, *, login=False, timeout=300, stdin_data=None):
    stdin = (
        None
        if stdin_data is None
        else stdin_data.encode("utf-8", "surrogateescape")
    )
    limit = taskbridge.positive_int(timeout, 300, taskbridge.MAX_TIMEOUT_SEC)
    return _ThreadedProcessHandle(lambda: _run(cmd_string, stdin, limit, login))

  def cleanup(self):
    """No-op for remote container."""


class TaskEnvironmentProvider(TerminalEnvironmentProvider):
  """Registers the `task` terminal environment provider with Hermes."""

  is_remote = True
  is_container = True

  @property
  def name(self) -> str:
    return "task"

  @property
  def env_description(self) -> str:
    return "the task's Linux container (no internet access)"

  def is_available(self) -> bool:
    return bool(os.environ.get("TASK_RELAY_URL"))

  def create_environment(
      self,
      *,
      cwd,
      timeout,
      task_id="default",
      image=None,
      container_config=None,
      **kwargs,
  ):
    del task_id, image, container_config, kwargs
    return TaskEnvironment(
        cwd=os.environ.get("TASK_WORKDIR") or cwd, timeout=timeout
    )


def register(ctx):
  """Registers terminal provider, vision tools, and PE system prompt section."""
  ctx.register_terminal_environment_provider(TaskEnvironmentProvider())

  if os.environ.get("PLE_ENABLE_VISION", "1") == "1" and os.environ.get(
      "TASK_RELAY_URL"
  ):
    ctx.register_tool(
        name="inspect_image",
        toolset="ple_vision",
        schema=ple_vision.INSPECT_IMAGE_SCHEMA,
        handler=ple_vision.handle_inspect_image,
        description="Visually inspect an image in the task container.",
    )
    ctx.register_tool(
        name="inspect_document_pages",
        toolset="ple_vision",
        schema=ple_vision.INSPECT_DOCUMENT_PAGES_SCHEMA,
        handler=ple_vision.handle_inspect_document_pages,
        description=(
            "Render and visually inspect PDF/DOCX/XLSX/PPTX/DXF pages in the"
            " task container."
        ),
    )

  for env_key, section_id in (
      ("PLE_PHASE_PROMPT_FILE", "ple_engineering_protocol"),
      ("PLE_PHASE_PROMPT_EXTRA_FILE", "ple_governance_precision_protocol"),
  ):
    prompt_file = os.environ.get(env_key)
    if prompt_file and os.path.isfile(prompt_file):
      try:
        content = pathlib.Path(prompt_file).read_text(encoding="utf-8").strip()
        if content:
          ctx.register_system_prompt_section(
              id=section_id,
              content=content[:3900],
              position="after_memory",
              max_chars=4000,
          )
      except Exception:  # pylint: disable=broad-exception-caught
        pass
