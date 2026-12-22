# ple-harness

An agent harness for [Physical-Engineering's Last Exam](https://www.kaggle.com/competitions/physical-engineerings-last-exam)
(PLE). It drives one model (`google-cloud/gemini-4-neon`) through long-horizon structural, civil, electrical and
mechanical engineering tasks, using the kit's WebSocket serve protocol.

The design goal is **cheap by default**: one engineer agent does the work, and the checks around it cost no model
tokens. The one extra model call, an independent review, runs once on a bounded budget.

## Design

```
 task ──► recon (no model) ──► engineer agent ──answer──► deliverable gate (no model) ──ok──► reviewer agent
              │                     ▲   ▲                         │                             │
              │ file map, tools,    │   └──── "fix these" ◄────────┘                             │
              │ output paths        └──────── "reviewer found…" ◄──────── issues ◄───────────────┘
              ▼                                                                       PASS ──► done(final summary)
```

| Stage | Model tokens | What it does |
|---|---|---|
| Recon | 0 | One shell command maps the project folders (sizes, types) and the tools and python modules in the container, so the engineer starts with a file map instead of spending turns on `ls`. Grader folders are never listed. |
| Target parsing | 0 | Extracts the output paths the task text asks for: absolute paths (`…/output/submission.zip`, `/app/output/`) in an output-type folder or next to an output verb, and relative files under an output-type folder (`output/solution.py`), resolved against the task's working directory. Generic regex; no task-specific logic. |
| Engineer | most | One tool-calling agent (`bash`, `read_file`, `write_file`, `edit_file`, plus the task's MCP apps). Prompted to read every input, compute with scripts, meet every hard constraint with margin before optimizing, propagate premise-changing findings to every conclusion, deliver early and refine. |
| Deliverable gate | 0 | When the engineer says it is done, a python check in the task container verifies each target exists and is a valid file of its type (zip/xlsx/docx integrity, `py_compile`, JSON parse, PDF/IFC headers, non-empty folders). Failures go back to the engineer (up to `GATE_ROUNDS`). |
| Reviewer | ~10–20 % | A fresh read-only agent with only the task, the engineer's summary and the target paths. It checks hard constraints first, then whether conclusions agree with the deliverable's own findings, then recomputes key numbers. `PASS` ends the task; otherwise its numbered issues go back to the engineer for one fix round, followed by the gate again. |

### Keeping a deliverable on every exit

On the dev set, the costliest failure was a run that ended without writing `submission.zip`, which scores 0. Every
way a run can end now goes through the zero-token deliverable check:

- **Stub detection.** Targets that already exist when the task starts (a provided `solution.py` stub, a template)
  are fingerprinted; a target still identical to its starting version counts as missing at every check.
- **Early check.** After `EARLY_TURNS` turns (or `EARLY_SEC`), the agent is told what is still missing, and again
  every `EARLY_EVERY` turns until it is fixed, so a first draft exists before the run can be cut short.
- **Budget warning.** `WARN_TURNS` turns (or `WARN_SEC`) before the cap, the agent is told to package, with the
  check's findings.
- **Turn-cap grace.** If deliverables are still broken at the turn cap, the agent gets `GRACE_TURNS` extra turns,
  once, to fix them and nothing else.
- **Throttling.** Transient provider errors are retried with capped backoff; empty replies (often a side effect of
  throttling) get a pause and a nudge instead of ending the run.

### Agent core

`agent_core.py` is the kit's `custom-openai` reference harness (Apache-2.0), split into `setup()`/`loop()` so several
roles can share it. From it we keep streaming, retries, context compaction, Claude cache breakpoints, Gemini thought
signatures and deadline handling. Our changes are marked `ple-harness` in the source. Each role has its own deadline
and turn cap. Only the engineer writes the final message.

### Why these choices

- **Missing or invalid deliverables score 0.** It is the cheapest failure to detect, so detection costs no tokens.
- **Hard constraints gate the score.** A constraint-graded task that misses any hard check loses all optimization
  credit, so the prompts demand margin in every scenario before any optimizing, and the reviewer checks those first.
- **A fresh reviewer is less anchored** than self-review in the same context. It runs once, on a time and turn
  budget, so cost stays bounded.
- **Rubric graders read the final message.** The engineer must end with a self-contained summary: paths, key
  numbers, assumptions, open items.
- **Cost is part of the ranking.** There are no planner/worker/critic fan-outs; every extra conversation re-reads
  the project.

## Settings (`env:` in `submission.yaml`)

| Variable | Code default | Submitted | Meaning |
|---|---|---|---|
| `MAX_TURNS` | 200 | 200 | Engineer model calls before a forced wrap-up |
| `GRACE_TURNS` | 20 | 20 | Extra turns, once, at the cap if deliverables are still broken |
| `GATE_ROUNDS` | 3 | 3 | Times the deliverable gate may send work back |
| `REVIEW_ROUNDS` | 1 | 1 | Independent review rounds (0 disables) |
| `REVIEW_TURNS` | 40 | 40 | Reviewer model calls |
| `REVIEW_SHARE` / `REVIEW_MAX_SEC` | 0.2 / 2400 | same | Share of remaining time (and cap, seconds) a review may use |
| `REVIEW_MIN_SEC` | 900 | 900 | Skip the review if less time than this remains |
| `EARLY_TURNS` / `EARLY_SEC` | 25 / 1800 | same | When the early deliverable check runs |
| `EARLY_EVERY` | 20 | 20 | Repeat the early check this often while it still finds problems |
| `WARN_TURNS` / `WARN_SEC` | 15 / 1200 | same | How long before the cap the budget warning comes |
| `COMPACT_AT_TOKENS` | 150000 | **50000** | Conversation size that triggers compaction (oldest tool output first) |
| `MAX_RETRIES` / `RETRY_CAP_SEC` | 60 / 300 | same | Transient-error retries and the longest single wait |
| `MAX_EMPTY_REPLIES` / `EMPTY_PAUSE_SEC` | 4 / 10 | same | Empty replies tolerated, and the pause before each nudge |
| `MAX_OUTPUT_TOKENS`, `REASONING_EFFORT` | 32000, model max | same | Passed to the model |

The model is `model_api` in `submission.yaml`. The code is model-agnostic: it runs unchanged on any of the
`google-cloud/<id>` models through the kit's OpenAI-compatible endpoint, and provider quirks live in the agent core.

## Running

From a clone of the kit (`google-research/ple`), with the model proxy running:

```bash
uv run python -m kit check ../ple-harness --env-file local.env       # build + smoke + MCP checks
uv run python -m kit validate ../ple-harness                         # entry format
uv run python eval/run.py ../ple-harness --env-file local.env        # 29 dev tasks -> artifacts/
```

`artifacts/` holds the output of `eval/run.py` for the submitted model and settings.

### Reproducing the submitted run

- **Machine:** one Linux VM with Docker (we used a GCP `n2-standard-16`: 16 vCPU, 64 GB RAM, 450 GB disk). The
  harness itself is light: each serve container peaked at about 51 MiB.
- **Model access:** the kit's model proxy with a Vertex AI project that can call `gemini-4-neon`; rubric tasks were
  judged by `claude-opus-5-5` (the official judge) through Anthropic's API (`JUDGE_BASE_URL`, `JUDGE_API_KEY`,
  `JUDGE_MODEL`).
- **Command:** `eval/run.py ../ple-harness --env-file local.env --trials 4` (4 tasks at a time); the 29 dev tasks
  took 12.5 hours, slowed by Vertex rate limiting (636 rejected calls, all retried).
- **No training:** the harness has no trained components; all behaviour is in the code and prompts here.

### Submitted run (`artifacts/`)

Run `ple-harness-20261221-132724`, 2026-12-21: **dev score 0.445** over 29 tasks, 9.2 M input / 0.35 M output tokens
per task on average. 28 tasks have gradable artifacts; `heat-rejection-life-cycle-cost` produced none.

**Provenance.** The run used a copy of this repository synced to the eval VM rather than a git checkout, so
`artifacts/manifest.json` records no harness tree (`"tree": null`). Every file of that copy was checked against
commit `0d27233` after the run: all 19 tracked files are byte-identical (SHA-256), with no extra or missing files.
This commit adds only `artifacts/` and this README section on top of `0d27233`.

## Tests

```bash
python -m pytest tests
```

The unit tests cover the model-free parts: deliverable checks, retries and empty replies, the early check and budget
warning, the turn-cap grace, and the prompt templates. `tests/e2e_local.py` runs the full flow on the host against a
real model, with a fake container session.

## Layout

| File | Role |
|---|---|
| `serve.py` | WebSocket entry point and orchestrator: recon, engineer, gate, review, fix |
| `agent_core.py` | Tool-calling loop, retries, compaction, deadlines (derived from the kit sample) |
| `taskbridge.py` | Task-container session and MCP tool bridge (kit sample) |
| `deliverables.py` | Target-path parsing and the zero-token deliverable check |
| `prompts.py` | Engineer, reviewer and checkpoint prompts |

## License

Code: Apache-2.0 (see `LICENSE`). Documentation (this README) and the Kaggle writeup: CC BY 4.0. `agent_core.py` and `taskbridge.py` come from Google's PLE kit samples (Apache-2.0) and
keep their copyright headers; `taskbridge.py` is unchanged, and `agent_core.py` states its modifications.
