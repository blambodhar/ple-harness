"""Grace turns at the turn cap when deliverables are still missing."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import agent_core  # noqa: E402
from test_budget_warning import text_reply, tool_reply  # noqa: E402
from test_retry import FakeSession, run  # noqa: E402


async def _ok_tool(name, args):
  return "ok"


def _agent(monkeypatch, max_turns, finish_at):
  monkeypatch.setattr(agent_core, "GRACE_TURNS", 3)
  session = FakeSession()
  agent = agent_core.Agent(session, max_turns=max_turns)
  agent.setup("sys", "user")
  n = {"i": 0}

  async def stream(*a, **k):
    n["i"] += 1
    if k.get("tool_choice") == "none":
      return text_reply("forced summary")
    return tool_reply(n["i"]) if n["i"] < finish_at else text_reply("done")

  agent.stream = stream
  agent.run_tool = _ok_tool
  return agent, session


def test_rescue_grants_grace_turns_once(monkeypatch):
  agent, session = _agent(monkeypatch, max_turns=5, finish_at=7)
  calls = []

  async def rescue():
    calls.append(agent.turns)
    return "Your turn budget is used up ... submission.zip: missing"

  assert run(agent.loop(rescue=rescue)) == "done"
  assert calls == [5]
  assert agent.turns == 7  # finished inside the 3 grace turns
  assert any("grace turns" in line for line in session.logs)


def test_rescue_not_needed_ends_at_cap(monkeypatch):
  agent, _ = _agent(monkeypatch, max_turns=5, finish_at=100)

  async def rescue():
    return None

  run(agent.loop(rescue=rescue))
  assert agent.turns == 5  # no grace when the deliverables are fine


def test_grace_is_bounded(monkeypatch):
  agent, _ = _agent(monkeypatch, max_turns=5, finish_at=100)
  calls = []

  async def rescue():
    calls.append(1)
    return "still missing"

  run(agent.loop(rescue=rescue))
  assert calls == [1]  # granted once only
  assert agent.turns == 8  # 5 + 3, then the forced summary
