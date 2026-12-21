"""A run that stalls on empty model replies still passes through the gate."""

import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import agent_core  # noqa: E402
from test_retry import FakeSession, make_reply, run  # noqa: E402


def _fast(monkeypatch):
  real_sleep = asyncio.sleep
  sleeps = []

  async def fast_sleep(s):
    sleeps.append(s)
    await real_sleep(0)

  monkeypatch.setattr(agent_core.asyncio, "sleep", fast_sleep)
  return sleeps


def test_empty_replies_go_through_gate_then_resume(monkeypatch):
  sleeps = _fast(monkeypatch)
  session = FakeSession()
  agent = agent_core.Agent(session)
  agent.setup("sys", "user")
  replies = [make_reply("") for _ in range(agent_core.MAX_EMPTY_REPLIES + 1)]
  replies.append(make_reply("done: /out/submission.zip written"))
  calls = {"n": 0}

  async def stream(*a, **k):
    calls["n"] += 1
    return replies.pop(0)

  gate_calls = []

  async def gate(answer):
    gate_calls.append(answer)
    # deliverable missing the first time; fine once the agent is back at work
    return "submission.zip is missing" if len(gate_calls) == 1 else None

  agent.stream = stream
  out = run(agent.loop(gate))
  assert out == "done: /out/submission.zip written"
  assert len(gate_calls) == 2  # once on the empty stall, once on the real answer
  assert any("gate sent work back" in line for line in session.logs)
  assert any(m["role"] == "user" and "submission.zip is missing" in str(m["content"])
             for m in agent.messages)
  # paused before each nudge, increasing
  assert sleeps[: agent_core.MAX_EMPTY_REPLIES] == [
      agent_core.EMPTY_PAUSE_SEC * i for i in range(1, agent_core.MAX_EMPTY_REPLIES + 1)
  ]


def test_empty_replies_end_run_when_gate_is_satisfied(monkeypatch):
  _fast(monkeypatch)
  agent = agent_core.Agent(FakeSession())
  agent.setup("sys", "user")
  agent.last_text = "earlier summary"
  calls = {"n": 0}

  async def stream(*a, **k):
    calls["n"] += 1
    return make_reply("")

  async def gate(answer):
    return None

  agent.stream = stream
  assert run(agent.loop(gate)) == "earlier summary"
  assert calls["n"] == agent_core.MAX_EMPTY_REPLIES + 1
