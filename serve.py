# Copyright 2026 Google LLC & PLE-PE-Hermes Contributors
# Licensed under the Apache License, Version 2.0

"""PLE-PE-Hermes: Multi-Phase Physical Engineering Harness on Hermes v0.22.2.

Architecture:
- Short tasks (< 30 min, e.g. `kit check` smoke / MCP / cancel):
  Runs a single fast Hermes pass with `FAST_SYSTEM_SECTION` and zero stray files.
- Full physical engineering tasks (>= 30 min, e.g. 6-hour PLE tasks):
  1. Phase 0 (Recon): Zero-token read-only workspace, addenda/revision hunter,
     installed engineering library scan, and MCP server tool categorization.
  2. Phase 1 (Lead Principal PE): Runs Hermes with task-container terminal
     (300s default / 600s max timeout), task-container multimodal vision tools
     (`inspect_image`, `inspect_document_pages`), MCP servers, subagent
     delegation, and the Lead PE Execution Protocol.
  3. Phase 2 (Independent Adversarial PE Auditor — Fresh Clean Context):
     Computes an objective filesystem diff (including ZIP member & Excel
     formula error scans), then launches a clean-context skeptical PE reviewer
     to independently verify hard gates, units, addenda, MCP actions, visuals,
     and optimization headroom.
  4. Phase 3 (Remediation & Optimization Loop): If the auditor reports
     `AUDIT_VERDICT: FAIL`, launches a focused remediation pass to fix every
     verified defect and re-audits (up to `PLE_MAX_AUDIT_ROUNDS` cycles).
"""

from __future__ import annotations

import asyncio
import contextlib
import json
import os
import pathlib
import re
import shutil
import tempfile
from typing import Any

import prompts
import recon
import taskbridge

HERE = pathlib.Path(__file__).resolve().parent
HERMES = "/opt/harness/venv/bin/hermes"

MAX_TURNS_LEAD = int(os.environ.get("PLE_MAX_TURNS_LEAD", "500"))
MAX_TURNS_AUDIT = int(os.environ.get("PLE_MAX_TURNS_AUDIT", "180"))
MAX_TURNS_FIX = int(os.environ.get("PLE_MAX_TURNS_FIX", "240"))
MAX_AUDIT_ROUNDS = int(os.environ.get("PLE_MAX_AUDIT_ROUNDS", "2"))
ENABLE_MULTIPHASE = os.environ.get("PLE_ENABLE_MULTIPHASE", "1") == "1"
ENABLE_VISION = os.environ.get("PLE_ENABLE_VISION", "1") == "1"

# Tasks shorter than this run single-pass fast mode (smoke/MCP/cancel tests).
MULTIPHASE_MIN_TOTAL_SEC = 1800
# Minimum remaining seconds required to start an audit or remediation pass.
MIN_AUDIT_REMAINING_SEC = 900
MIN_FIX_REMAINING_SEC = 900
BUDGET_MARGIN_SEC = 300
STOP_BEFORE_SEC = 75

OPENAI_PROVIDER = "task-model"
OPENAI_KEY_ENV = "TASK_MODEL_API_KEY"
NATIVE_THINKING_ENV = "HERMES_NATIVE_THINKING_BASE_URL"

AUX_TIMEOUT_SEC = 1800
REQUEST_TIMEOUT_SEC = 3600
STREAM_IDLE_SEC = 1800
TIMEOUTS = {
    "request_timeout_seconds": REQUEST_TIMEOUT_SEC,
    "stale_timeout_seconds": STREAM_IDLE_SEC,
}
TIMEOUT_ENV = {
    "HERMES_API_TIMEOUT": str(REQUEST_TIMEOUT_SEC),
    "HERMES_STREAM_STALE_TIMEOUT": str(STREAM_IDLE_SEC),
    "HERMES_API_CALL_STALE_TIMEOUT": str(STREAM_IDLE_SEC),
    "HERMES_STREAM_READ_TIMEOUT": str(STREAM_IDLE_SEC),
}

CLAUDE_CONTEXT = 1_000_000
GEMINI_CONTEXT = 1_048_576
DELEGATE_MAX_ITERATIONS = int(os.environ.get("PLE_DELEGATE_ITERS", "80"))
HIGHEST_EFFORT = (("claude", "max"), ("glm", "max"))

DISABLED_TOOLSETS = [
    "web",
    "search",
    "x_search",
    "browser",
    "vision",
    "video",
    "image_gen",
    "video_gen",
    "tts",
    "memory",
    "session_search",
    "cronjob",
    "clarify",
    "code_execution",
    "computer_use",
    "kanban",
    "connections",
]

VERDICT_RE = re.compile(
    r"AUDIT_VERDICT\s*:\s*\*?\*?\s*(PASS|FAIL)\b", re.IGNORECASE
)


def reasoning_effort() -> str:
  model = os.environ.get("MODEL_NAME", "").lower()
  return os.environ.get("REASONING_EFFORT") or next(
      (level for name, level in HIGHEST_EFFORT if name in model), "high"
  )


def known_context_length() -> int | None:
  model = os.environ.get("MODEL_NAME", "").lower()
  if "claude" in model:
    return CLAUDE_CONTEXT
  if "gemini" in model:
    return GEMINI_CONTEXT
  return None


def model_provider() -> tuple[str, dict[str, Any], dict[str, str]]:
  name = os.environ["MODEL_NAME"]
  env = {OPENAI_KEY_ENV: os.environ.get("MODEL_API_KEY", "")}
  if os.environ.get("ANTHROPIC_BASE_URL"):
    env[NATIVE_THINKING_ENV] = os.environ["ANTHROPIC_BASE_URL"]
    config = {"model": name, "providers": {"anthropic": TIMEOUTS}}
    return "anthropic", config, env
  entry = {
      "base_url": os.environ["MODEL_BASE_URL"],
      "key_env": OPENAI_KEY_ENV,
      "api_mode": "chat_completions",
      **TIMEOUTS,
  }
  model_cfg: dict[str, Any] = {"default": name, "provider": OPENAI_PROVIDER}
  ctx_len = known_context_length()
  if ctx_len is not None:
    model_cfg["context_length"] = ctx_len
  return (
      OPENAI_PROVIDER,
      {
          "model": model_cfg,
          "providers": {OPENAI_PROVIDER: entry},
      },
      env,
  )


def summary_route() -> dict[str, Any]:
  route: dict[str, Any] = {
      "provider": "custom",
      "model": os.environ["MODEL_NAME"],
      "base_url": os.environ["MODEL_BASE_URL"],
      "key_env": OPENAI_KEY_ENV,
      "timeout": AUX_TIMEOUT_SEC,
      "no_progress_timeout": AUX_TIMEOUT_SEC,
  }
  ctx_len = known_context_length()
  if ctx_len is not None:
    route["context_length"] = ctx_len
  return route


def hermes_config(
    session: taskbridge.Session,
    relay: taskbridge.Relay,
    model: dict[str, Any],
    *,
    max_turns: int,
    enable_vision: bool,
    disable_delegation: bool = False,
) -> dict[str, Any]:
  toolsets = ["hermes-cli"]
  if enable_vision:
    toolsets.append("ple_vision")
  disabled = list(DISABLED_TOOLSETS)
  if disable_delegation:
    disabled.append("delegation")
  return {
      **model,
      "toolsets": toolsets,
      "agent": {
          "max_turns": max_turns,
          "disabled_toolsets": disabled,
          "reasoning_effort": reasoning_effort(),
      },
      "memory": {"memory_enabled": False, "user_profile_enabled": False},
      "compression": {"enabled": True, "threshold": 0.85},
      "terminal": {"backend": "task", "cwd": session.workdir, "timeout": 300},
      "delegation": {"max_iterations": DELEGATE_MAX_ITERATIONS},
      "checkpoints": {"enabled": False},
      "auxiliary": {
          "title_generation": {"enabled": False},
          "compression": summary_route(),
          "vision": {"timeout": AUX_TIMEOUT_SEC},
      },
      "curator": {"enabled": False},
      "security": {"allow_lazy_installs": False},
      "updates": {"check": False},
      "plugins": {"enabled": ["task_env"]},
      "mcp_servers": {
          s["name"]: {"url": relay.mcp_url(s["name"])}
          for s in session.mcp_servers
      },
  }


def compute_run_budget(phase_cap_sec: float) -> int:
  """Sizes Hermes --run-budget so its 80% wrap-up warning fires safely."""
  wrap_up = taskbridge.time_share(phase_cap_sec, BUDGET_MARGIN_SEC, fraction=0.35)
  return max(1, int((wrap_up or phase_cap_sec) / 0.8))


class Events:
  """Collects Hermes stream-json events and tracks latest answer text."""

  def __init__(self, session: taskbridge.Session, *, update_final: bool = True):
    self.session = session
    self.update_final = update_final
    self.result: dict[str, Any] = {}
    self.tail: list[str] = []
    self.latest_text = ""
    self.activity_count = 0

  async def on_line(self, line: bytes) -> None:
    try:
      event = json.loads(line)
    except ValueError:
      return
    kind = event.get("type") if isinstance(event, dict) else None
    if kind == "result":
      self.result = event
      self.activity_count += 1
    elif kind in ("tool_use", "tool_result"):
      self.tail = []
      self.activity_count += 1
    elif kind == "text" and isinstance(event.get("text"), str):
      self.activity_count += 1
      self.tail.append(event["text"])
      joined = "".join(self.tail).strip()
      if joined:
        self.latest_text = joined
        if self.update_final:
          self.session.final_message = joined

  @property
  def answer(self) -> str:
    text = self.result.get("text")
    if isinstance(text, str) and text.strip():
      return text.strip()
    return self.latest_text


async def _flush_usage(
    session: taskbridge.Session,
    events: Events,
    vision_log: pathlib.Path,
) -> tuple[int, int]:
  """Reports Hermes + vision-plugin token usage for one phase."""
  model = os.environ["MODEL_NAME"]
  in_tok = 0
  out_tok = 0
  tokens = events.result.get("tokens")
  if isinstance(tokens, dict) and tokens:
    n = {k: v for k, v in tokens.items() if isinstance(v, int)}
    read = n.get("cache_read", 0)
    in_tok = n.get("input", 0) + read + n.get("cache_write", 0)
    out_tok = n.get("output", 0)
    await session.usage(
        model,
        input_tokens=in_tok,
        output_tokens=out_tok,
        cache_read_tokens=read,
    )
  if vision_log.exists():
    with contextlib.suppress(OSError):
      for raw in vision_log.read_text(encoding="utf-8", errors="replace").splitlines():
        try:
          item = json.loads(raw)
        except ValueError:
          continue
        v_in = int(item.get("input_tokens") or 0)
        v_out = int(item.get("output_tokens") or 0)
        v_cache = int(item.get("cache_read_tokens") or 0)
        if v_in or v_out:
          in_tok += v_in
          out_tok += v_out
          await session.usage(
              model,
              input_tokens=v_in,
              output_tokens=v_out,
              cache_read_tokens=v_cache,
          )
  return in_tok, out_tok


async def run_hermes_phase(
    session: taskbridge.Session,
    relay: taskbridge.Relay,
    *,
    phase_name: str,
    query_text: str,
    system_section: str,
    max_turns: int,
    phase_cap_sec: float | None,
    enable_vision: bool,
    update_final: bool,
    disable_delegation: bool = False,
    extra_system_section: str | None = None,
) -> tuple[str, int, int, int]:
  """Runs one isolated Hermes subprocess phase with its own fresh scratch home.

  Returns:
    `(answer_text, exit_code, output_tokens, activity_count)`
  """
  with tempfile.TemporaryDirectory(
      prefix=f"hermes-{phase_name}-", ignore_cleanup_errors=True
  ) as scratch:
    home = pathlib.Path(scratch)
    shutil.copytree(HERE / "task_env", home / "plugins" / "task_env")
    (home / "cache").mkdir()
    (home / "cache" / "terminal-output").touch()

    query_file = home / "task.md"
    query_file.write_text(query_text, encoding="utf-8")
    prompt_file = home / "phase_system.md"
    prompt_file.write_text(system_section, encoding="utf-8")
    extra_prompt_file = home / "phase_system_extra.md"
    if extra_system_section:
      extra_prompt_file.write_text(extra_system_section, encoding="utf-8")
    vision_log = home / "vision_usage.jsonl"

    provider, model, model_env = model_provider()
    (home / "config.yaml").write_text(
        json.dumps(
            hermes_config(
                session,
                relay,
                model,
                max_turns=max_turns,
                enable_vision=enable_vision,
                disable_delegation=disable_delegation,
            ),
            indent=2,
        ),
        encoding="utf-8",
    )

    env = {
        k: v
        for k, v in relay.env().items()
        if not k.startswith(("OPENAI_", "MODEL_"))
    }
    env.update(
        model_env,
        **TIMEOUT_ENV,
        HERMES_HOME=str(home),
        TERMINAL_ENV="task",
        TERMINAL_CWD=session.workdir,
        TASK_WORKDIR=session.workdir,
        TASKBRIDGE_DIR=str(HERE),
        PLE_ENABLE_VISION="1" if enable_vision else "0",
        PLE_VISION_BASE_URL=os.environ.get("MODEL_BASE_URL", ""),
        PLE_VISION_API_KEY=os.environ.get("MODEL_API_KEY", ""),
        PLE_VISION_MODEL=os.environ.get("MODEL_NAME", ""),
        PLE_VISION_USAGE_LOG=str(vision_log),
        PLE_PHASE_PROMPT_FILE=str(prompt_file),
        PLE_PHASE_PROMPT_EXTRA_FILE=(
            str(extra_prompt_file) if extra_system_section else ""
        ),
        NO_COLOR="1",
        TERM="dumb",
    )

    left = session.time_left()
    effective_cap: float | None = phase_cap_sec
    if left is not None:
      safe_left = max(10.0, left - STOP_BEFORE_SEC)
      effective_cap = (
          min(effective_cap, safe_left)
          if effective_cap is not None
          else safe_left
      )

    argv = [
        HERMES,
        "--yolo",
        "chat",
        "--query-file",
        str(query_file),
        "--format",
        "stream-json",
        "--model",
        os.environ["MODEL_NAME"],
        "--provider",
        provider,
        "--ignore-rules",
        "--source",
        "tool",
    ]
    if effective_cap is not None:
      argv += ["--run-budget", str(compute_run_budget(effective_cap))]

    events = Events(session, update_final=update_final)
    await session.log(
        f"ple-pe: starting phase={phase_name} max_turns={max_turns}"
        f" cap={int(effective_cap) if effective_cap is not None else 'none'}s"
        f" vision={enable_vision}"
    )

    # Enforce per-phase cap cleanly without shortening the session's own clock.
    # Retry once after brief backoff if Hermes exits immediately with 0 tokens
    # and 0 activity (e.g. transient model-proxy drop).
    stop_before = STOP_BEFORE_SEC
    exit_code = -1
    out_tokens = 0
    for attempt in range(2):
      if attempt > 0:
        await session.log(
            f"ple-pe: retrying phase={phase_name} after zero-output failure"
        )
        await asyncio.sleep(15)
        events = Events(session, update_final=update_final)
      try:
        if left is not None and effective_cap is not None:
          coro = taskbridge.run_process(
              argv,
              session,
              env=env,
              cwd=str(home),
              on_line=events.on_line,
              stop_before_sec=stop_before,
              log_prefix=f"hermes[{phase_name}]: ",
          )
          try:
            done = await asyncio.wait_for(coro, timeout=effective_cap + 15)
            exit_code = done.code
          except asyncio.TimeoutError:
            await session.log(f"ple-pe: phase={phase_name} reached phase cap")
            exit_code = -1
        else:
          done = await taskbridge.run_process(
              argv,
              session,
              env=env,
              cwd=str(home),
              on_line=events.on_line,
              stop_before_sec=stop_before,
              log_prefix=f"hermes[{phase_name}]: ",
          )
          exit_code = done.code
      finally:
        _, phase_out = await _flush_usage(session, events, vision_log)
        out_tokens += phase_out
      if (
          exit_code == 0
          or out_tokens > 0
          or events.activity_count > 0
          or bool(events.answer)
      ):
        break
      rem = session.time_left()
      if rem is not None and rem < 300:
        break
    await session.log(
        f"ple-pe: finished phase={phase_name} exit={exit_code}"
        f" out_tokens={out_tokens} answer_chars={len(events.answer)}"
    )
    return events.answer, exit_code, out_tokens, events.activity_count


def parse_audit_verdict(report: str) -> str:
  """Parses `PASS`, `FAIL`, or `UNKNOWN` from the Independent PE Auditor report."""
  if not report or not report.strip():
    return "UNKNOWN"
  matches = VERDICT_RE.findall(report)
  if matches:
    return matches[-1].upper()
  # Fallback heuristic: if explicit P0/P1 defect tags appear, treat as FAIL.
  if re.search(r"\[P[01]-[A-Z/]+\]", report):
    return "FAIL"
  if re.search(r"\bVERDICT\b.*\bPASS\b", report, re.IGNORECASE):
    return "PASS"
  return "UNKNOWN"


async def solve(session: taskbridge.Session) -> str:
  """Orchestrates fast mode (short tests) or full multi-phase PE workflow."""
  total_left = session.time_left()
  is_short = (
      not ENABLE_MULTIPHASE
      or (total_left is not None and total_left < MULTIPHASE_MIN_TOTAL_SEC)
  )

  async with taskbridge.Relay(session) as relay:
    if is_short:
      answer, code, out_tok, activity = await run_hermes_phase(
          session,
          relay,
          phase_name="fast",
          query_text=session.instruction,
          system_section=prompts.FAST_SYSTEM_SECTION,
          max_turns=120,
          phase_cap_sec=None,
          enable_vision=False,
          update_final=True,
          disable_delegation=True,
      )
      if code != 0 and out_tok == 0 and activity == 0 and not answer:
        raise RuntimeError(f"hermes exited with code {code} before output")
      return answer or session.final_message or f"hermes exited with code {code}."

    # --- Phase 0: Deterministic Pre-Flight Reconnaissance ---
    await session.log("ple-pe: Phase 0 pre-flight recon")
    rec = await recon.collect_workspace_brief(session)
    await session.log(
        f"ple-pe: recon found {rec.total_files} file(s),"
        f" {len(session.mcp_servers)} MCP server(s)"
    )

    # --- Phase 1: Lead Principal Physical Engineer ---
    left = session.time_left()
    if left is not None and MAX_AUDIT_ROUNDS > 0:
      # Allocate ~65% to Lead PE, reserving up to 2 hours on 6-hour tasks for
      # blind adversarial PE audit, remediation, and optimization cycles.
      reserve_for_qa = min(max(left * 0.35, 2400.0), 7200.0)
      lead_cap = max(900.0, left - reserve_for_qa)
    else:
      lead_cap = None

    lead_query = prompts.build_lead_query(
        instruction=session.instruction,
        recon_brief=rec.brief_markdown,
        workdir=session.workdir,
        minutes_left=int(lead_cap // 60) if lead_cap is not None else None,
    )
    best_summary, code, out_tok, activity = await run_hermes_phase(
        session,
        relay,
        phase_name="lead",
        query_text=lead_query,
        system_section=prompts.LEAD_SYSTEM_SECTION,
        extra_system_section=prompts.LEAD_GOVERNANCE_SECTION,
        max_turns=MAX_TURNS_LEAD,
        phase_cap_sec=lead_cap,
        enable_vision=ENABLE_VISION,
        update_final=True,
    )
    if code != 0 and out_tok == 0 and activity == 0 and not best_summary:
      raise RuntimeError(f"lead hermes exited with code {code} before output")
    if best_summary:
      session.final_message = best_summary

    # --- Phases 2 & 3: Independent Blind PE Audit & Remediation Loop ---
    prev_audit_report: str | None = None
    for round_idx in range(1, MAX_AUDIT_ROUNDS + 1):
      left = session.time_left()
      if left is not None and left < MIN_AUDIT_REMAINING_SEC:
        await session.log(
            f"ple-pe: skipping audit round {round_idx} ({int(left)}s left)"
        )
        break

      diff_report = await recon.collect_deliverable_diff(
          session, rec.baseline_files
      )
      audit_cap = (
          min(3000.0, max(600.0, left * 0.30)) if left is not None else 3000.0
      )
      # Keep Round 1 blind to the lead's summary when disk deliverables exist
      # (prevents confirmation bias on numeric/CAD tasks); pass candidate final
      # message when no files were created/modified (pure text/MCP-world tasks)
      # or on Round 2+ so final_message.md itself is audited for contradictions.
      no_disk_changes = "Created: **0** | Modified: **0**" in diff_report
      audit_query = prompts.build_auditor_query(
          instruction=session.instruction,
          recon_brief=rec.brief_markdown,
          deliverable_diff=diff_report,
          prior_audit_context=prev_audit_report if round_idx > 1 else None,
          audit_round=round_idx,
          workdir=session.workdir,
          candidate_final_message=(
              best_summary if (no_disk_changes or round_idx > 1) else None
          ),
      )
      try:
        audit_report, _, _, _ = await run_hermes_phase(
            session,
            relay,
            phase_name=f"audit-r{round_idx}",
            query_text=audit_query,
            system_section=prompts.AUDITOR_SYSTEM_SECTION,
            extra_system_section=prompts.AUDITOR_GOVERNANCE_SECTION,
            max_turns=MAX_TURNS_AUDIT,
            phase_cap_sec=audit_cap,
            enable_vision=ENABLE_VISION,
            update_final=False,
        )
      except Exception as exc:  # pylint: disable=broad-exception-caught
        await session.log(
            f"ple-pe: audit round {round_idx} errored ({exc}); keeping current deliverables"
        )
        break

      verdict = parse_audit_verdict(audit_report)
      prev_audit_report = audit_report
      await session.log(
          f"ple-pe: audit round {round_idx} verdict={verdict}"
          f" report_head={audit_report[:800]!r}"
          f" report_tail={audit_report[-600:]!r}"
      )
      if verdict == "PASS":
        break
      if verdict == "UNKNOWN":
        await session.log(
            f"ple-pe: audit round {round_idx} inconclusive; stopping audit loop"
        )
        break

      # --- Phase 3: Targeted Remediation & Optimization ---
      left = session.time_left()
      if left is not None and left < MIN_FIX_REMAINING_SEC:
        await session.log(
            f"ple-pe: skipping remediation round {round_idx} ({int(left)}s left)"
        )
        break

      is_last_round = round_idx == MAX_AUDIT_ROUNDS
      if left is not None:
        fix_cap = (
            max(480.0, left - STOP_BEFORE_SEC - 60.0)
            if is_last_round
            else min(4200.0, max(600.0, left * 0.55))
        )
      else:
        fix_cap = 4200.0

      fix_query = prompts.build_remediator_query(
          instruction=session.instruction,
          recon_brief=rec.brief_markdown,
          deliverable_diff=diff_report,
          audit_report=audit_report,
          fix_round=round_idx,
          workdir=session.workdir,
          minutes_left=int(fix_cap // 60) if fix_cap is not None else None,
      )
      try:
        # Keep update_final=False while running so an interrupted or terse
        # remediation pass never overwrites a complete Phase 1 engineering memo.
        fixed_summary, _, _, _ = await run_hermes_phase(
            session,
            relay,
            phase_name=f"fix-r{round_idx}",
            query_text=fix_query,
            system_section=prompts.REMEDIATOR_SYSTEM_SECTION,
            extra_system_section=prompts.LEAD_GOVERNANCE_SECTION,
            max_turns=MAX_TURNS_FIX,
            phase_cap_sec=fix_cap,
            enable_vision=ENABLE_VISION,
            update_final=False,
        )
        cleaned = (fixed_summary or "").strip()
        if cleaned:
          prev = (best_summary or "").strip()
          if not prev or len(cleaned) >= max(300, int(len(prev) * 0.5)):
            best_summary = cleaned
          else:
            best_summary = (
                f"{prev}\n\n---\n"
                f"## Post-Audit Remediation Updates (Round {round_idx})\n\n"
                f"{cleaned}"
            )
          session.final_message = best_summary
      except Exception as exc:  # pylint: disable=broad-exception-caught
        await session.log(
            f"ple-pe: remediation round {round_idx} errored ({exc}); preserving prior summary"
        )
        break

    # Best-effort cleanup of temp workspace inside task container? Keep /tmp/.ple_work
    # untouched (it is outside deliverable paths and helpful for trajectory debugging).
    with contextlib.suppress(Exception):
      pass

    return (
        best_summary
        or session.final_message
        or "Engineering task completed; see deliverables in task container."
    )


if __name__ == "__main__":
  taskbridge.run(solve)
