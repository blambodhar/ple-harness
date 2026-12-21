# Copyright 2026 ple-harness authors
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""ple-harness: engineer -> deliverable gate -> independent review -> fix.

1. Recon (no model tokens): map project files and tools, and parse the output
   paths the task asks for.
2. Engineer: one tool-calling agent does the task (agent_core.Agent).
3. Gate (no model tokens): when the engineer says it is done, check every
   deliverable exists and is a valid file of its format; if not, send it back.
4. Review: a fresh read-only agent inspects the deliverables against the task
   and recomputes key numbers. Its issues go back to the engineer for a fix
   round. Then the gate runs again.

Settings (env, all optional): MAX_TURNS (engineer model calls, default 200),
GATE_ROUNDS (default 3), REVIEW_ROUNDS (default 1), REVIEW_TURNS (default 40),
REVIEW_SHARE (share of the remaining time a review may use, default 0.2),
REVIEW_MIN_SEC (minimum time left to start a review, default 900), plus the
agent_core settings MAX_OUTPUT_TOKENS, COMPACT_AT_TOKENS, REASONING_EFFORT.
"""

from __future__ import annotations

import os
import re
import sys
import time

import agent_core
import deliverables
import prompts
import taskbridge

MAX_TURNS = int(os.environ.get("MAX_TURNS", "200"))
GATE_ROUNDS = int(os.environ.get("GATE_ROUNDS", "3"))
REVIEW_ROUNDS = int(os.environ.get("REVIEW_ROUNDS", "1"))
REVIEW_TURNS = int(os.environ.get("REVIEW_TURNS", "40"))
REVIEW_SHARE = float(os.environ.get("REVIEW_SHARE", "0.2"))
REVIEW_MIN_SEC = float(os.environ.get("REVIEW_MIN_SEC", "900"))
REVIEW_MAX_SEC = float(os.environ.get("REVIEW_MAX_SEC", "2400"))
RECON_CHARS = 14_000

READ_ONLY_TOOLS = [
    t for t in agent_core.TOOLS if t["function"]["name"] in ("bash", "read_file")
]


def log(text: str) -> None:
  print(f"[ple-harness] {text}", file=sys.stderr, flush=True)


async def recon(session: taskbridge.Session) -> str:
  try:
    result = await session.exec(deliverables.recon_command(), 90)
    return agent_core.clip(result.get("output") or "", RECON_CHARS)
  except taskbridge.TaskError as exc:
    return f"(scan failed: {exc})"


async def check_report(
    session: taskbridge.Session, targets: deliverables.Targets
) -> str | None:
  """Runs the zero-token deliverable check; returns its raw report."""
  if not targets.items:
    return None
  paths = [t.path for t in targets.items]
  try:
    result = await session.exec(deliverables.check_command(paths), 120)
  except taskbridge.TaskError as exc:
    log(f"gate check failed: {exc}")
    return None
  return result.get("output") or ""


async def gate_problems(
    session: taskbridge.Session,
    targets: deliverables.Targets,
    baseline: dict[str, str] | None = None,
) -> list[str]:
  report = await check_report(session, targets)
  if report is None:
    return []
  return deliverables.problems(report, targets, baseline)


async def review(
    session: taskbridge.Session,
    main: agent_core.Agent,
    summary: str,
    targets: deliverables.Targets,
) -> str | None:
  """Runs a fresh read-only reviewer; returns its issues, or None for PASS."""
  left = main.time_left()
  budget = min(REVIEW_MAX_SEC, (left or REVIEW_MAX_SEC) * REVIEW_SHARE)
  reviewer = agent_core.Agent(
      session,
      tools=READ_ONLY_TOOLS,
      owns_final=False,
      label="review",
      max_turns=REVIEW_TURNS,
  )
  reviewer.stop_at = time.monotonic() + budget
  reviewer.setup(
      prompts.REVIEW_SYSTEM.format(workdir=session.workdir),
      prompts.REVIEW_USER.format(
          instruction=session.instruction,
          summary=summary or "(no summary)",
          targets=targets.render(),
      ),
  )
  await session.log(f"review: starting ({int(budget)} s budget)")
  try:
    verdict = (await reviewer.loop()).strip()
  except Exception as exc:  # pylint: disable=broad-except
    # a failed review must never sink the task
    await session.log(f"review failed: {type(exc).__name__}: {exc}")
    return None
  finally:
    for k, v in reviewer.tokens.items():
      main.tokens[k] += v
  # the full verdict (up to 6k chars) is what failure analysis needs later
  await session.log(f"review verdict: {verdict[:6000]}")
  if not verdict or re.fullmatch(r"\W*PASS\W*", verdict, re.I):
    return None
  if re.match(r"\W*PASS\b", verdict) and not re.search(r"^\s*\d+[.)]", verdict, re.M):
    return None
  return verdict


async def solve(session: taskbridge.Session) -> str:
  started = time.monotonic()
  main = agent_core.Agent(session, label="main", max_turns=MAX_TURNS)
  mcp_section = await main.connect_mcp()
  targets = deliverables.extract(session.instruction, session.workdir)
  scan = await recon(session)
  # fingerprints of targets that already exist (stubs, templates): a target
  # still identical to its starting version at a check is not a deliverable
  baseline = deliverables.fingerprints(
      await check_report(session, targets) or ""
  )
  if baseline:
    await session.log("pre-existing targets: " + ", ".join(baseline))
  left = main.time_left()
  log(
      f"task: workdir {session.workdir}, model {agent_core.MODEL},"
      f" {len(session.mcp_servers)} MCP server(s), {len(targets.items)}"
      " target path(s)"
  )
  await session.log("targets: " + ", ".join(t.path for t in targets.items))
  main.setup(
      prompts.SYSTEM.format(
          workdir=session.workdir,
          mcp=mcp_section,
          minutes=int(left / 60) if left else "unlimited",
      ),
      session.instruction
      + prompts.CONTEXT.format(targets=targets.render(), recon=scan),
  )

  rounds = {"gate": 0, "review": 0}

  async def gate(answer: str) -> str | None:
    if rounds["gate"] < GATE_ROUNDS:
      found = await gate_problems(session, targets, baseline)
      if found:
        rounds["gate"] += 1
        await session.log(f"gate: {found}")
        return prompts.GATE.format(problems="\n".join(f"- {p}" for p in found))
    left = main.time_left()
    if (
        rounds["review"] < REVIEW_ROUNDS
        and (left is None or left > REVIEW_MIN_SEC)
        and (not MAX_TURNS or main.turns < MAX_TURNS - 5)
    ):
      rounds["review"] += 1
      issues = await review(session, main, answer, targets)
      if issues:
        rounds["gate"] = min(rounds["gate"], GATE_ROUNDS - 1)
        return prompts.REVIEW_FEEDBACK.format(issues=issues)
    return None

  async def warn(budget: str) -> str:
    # zero-token deliverable check while the agent can still act on it
    found = await gate_problems(session, targets, baseline)
    await session.log(f"budget warning ({budget} left): {found or 'outputs ok'}")
    problems = (
        prompts.WARN_PROBLEMS.format(
            problems="\n".join(f"- {p}" for p in found)
        )
        if found
        else ""
    )
    return prompts.WARN.format(budget=budget, problems=problems)

  async def early() -> str | None:
    # zero-token check that a first version of every deliverable exists
    found = await gate_problems(session, targets, baseline)
    if not found:
      return None
    return prompts.EARLY.format(problems="\n".join(f"- {p}" for p in found))

  async def rescue() -> str | None:
    # zero-token check at the turn cap: grace turns only to package outputs
    found = await gate_problems(session, targets, baseline)
    if not found:
      return None
    return prompts.RESCUE.format(
        turns=agent_core.GRACE_TURNS,
        problems="\n".join(f"- {p}" for p in found),
    )

  final = await main.loop(gate, warn, early, rescue)
  t = main.tokens
  await session.log(
      f"done in {int(time.monotonic() - started)} s, {main.turns} engineer"
      f" turns, tokens in={t['input']} out={t['output']} cached={t['cached']}"
  )
  return final or session.final_message


if __name__ == "__main__":
  taskbridge.run(solve)
