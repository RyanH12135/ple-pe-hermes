# PLE-PE-Hermes: Physical-Engineering Agent Harness

An open-source, multi-phase physical engineering agent harness built on top of
[Hermes Agent](https://github.com/NousResearch/hermes-agent) (`v0.22.2`) for
**Physical-Engineering's Last Exam (PLE)**.

## Architecture Highlights

1. **Zero-Token Pre-Flight Workspace & MCP Reconnaissance (`recon.py`)**
   - Scans project directories before Phase 1 starts, flagging high-signal
     governance documents (addenda, revisions, bulletins, RFIs, EOR comments,
     emails, approval orders), CAD/BIM/drawing formats, available Python
     engineering libraries, and all task MCP app servers.
2. **Task-Container Multimodal Vision & Document Renderer (`task_env/vision.py`)**
   - Exposes `inspect_image` and `inspect_document_pages` (supporting `.pdf`,
     `.docx`, `.xlsx`, `.pptx`, `.dxf`, `.png`, `.jpg`, `.webp`, with optional
     normalized zoom crops) inside the remote task container.
   - Calls only the declared `model_api` via `MODEL_BASE_URL` and logs all token
     usage cleanly to the evaluator.
3. **PE Execution Protocol (`prompts.py`)**
   - Injects bounded, phase-specific system prompt sections via Hermes's
     `PluginContext.register_system_prompt_section`, enforcing revision
     precedence, unit-annotated Python calculations, 3D spatial clash checks,
     hard-gate compliance (`G = 1`), and objective optimization (`O'`).
4. **Independent Clean-Context Adversarial PE Auditor & Remediation Loop (`serve.py`)**
   - After Phase 1 completes on full engineering tasks, captures an objective
     deliverable diff (including ZIP member listings and Excel formula error
     scans) and launches a fresh-context, read-only PE Auditor to independently
     re-verify deliverables, addenda, MCP states, calculations, visuals, and
     optimization headroom.
   - Runs targeted remediation & re-verification rounds (`PLE_MAX_AUDIT_ROUNDS`)
     while respecting `agent_timeout_sec`.
5. **Fast Mode for Smoke/MCP Tests**
   - Automatically uses single-pass fast execution on short tasks (`< 30 min`)
     so `kit check` smoke, MCP, and cancel checks run cleanly with zero extra
     files in `/app`.

## Switching Models

Update `model_api` in `submission.yaml` to any Google-sponsored model (e.g.,
`google-cloud/gemini-3.8-flash` for fast local iteration, or
`google-cloud/gemini-4-neon` for full competition runs).

## License

Apache 2.0. See [LICENSE](LICENSE).
