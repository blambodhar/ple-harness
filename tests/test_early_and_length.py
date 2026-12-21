"""Early-delivery check, output-limit stalls, and empty-reply logging."""

import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import agent_core  # noqa: E402
from test_budget_warning import text_reply, tool_reply  # noqa: E402
from test_retry import FakeSession, run  # noqa: E402


def _fast(monkeypatch):
  real_sleep = asyncio.sleep

  async def fast_sleep(s):
    await real_sleep(0)

  monkeypatch.setattr(agent_core.asyncio, "sleep", fast_sleep)


async def _ok_tool(name, args):
  return "ok"


def test_early_check_fires_once_and_reminds(monkeypatch):
  monkeypatch.setattr(agent_core, "EARLY_TURNS", 3)
  session = FakeSession()
  agent = agent_core.Agent(session)
  agent.setup("sys", "user")
  n = {"i": 0}

  async def stream(*a, **k):
    n["i"] += 1
    return tool_reply(n["i"]) if n["i"] < 8 else text_reply("done")

  calls = []

  async def early():
    calls.append(agent.turns)
    return "Progress check: /out/submission.zip: missing"

  agent.stream = stream
  agent.run_tool = _ok_tool
  assert run(agent.loop(early=early)) == "done"
  assert calls == [3]  # exactly once, at EARLY_TURNS
  reminders = [m for m in agent.messages
               if m["role"] == "user" and "Progress check" in str(m["content"])]
  assert len(reminders) == 1
  assert any("early check" in line for line in session.logs)


def test_early_check_repeats_until_deliverables_exist(monkeypatch):
  monkeypatch.setattr(agent_core, "EARLY_TURNS", 2)
  monkeypatch.setattr(agent_core, "EARLY_EVERY", 3)
  agent = agent_core.Agent(FakeSession())
  agent.setup("sys", "user")
  n = {"i": 0}

  async def stream(*a, **k):
    n["i"] += 1
    return tool_reply(n["i"]) if n["i"] < 15 else text_reply("done")

  calls = []

  async def early():
    calls.append(agent.turns)
    # the deliverable appears after turn 6
    return "Progress check: stub unchanged" if agent.turns < 6 else None

  agent.stream = stream
  agent.run_tool = _ok_tool
  assert run(agent.loop(early=early)) == "done"
  assert calls == [2, 5, 8]  # repeats every 3 turns, stops once satisfied


def test_early_check_silent_when_deliverables_exist(monkeypatch):
  monkeypatch.setattr(agent_core, "EARLY_TURNS", 2)
  agent = agent_core.Agent(FakeSession())
  agent.setup("sys", "user")
  n = {"i": 0}

  async def stream(*a, **k):
    n["i"] += 1
    return tool_reply(n["i"]) if n["i"] < 4 else text_reply("done")

  async def early():
    return None

  agent.stream = stream
  agent.run_tool = _ok_tool
  assert run(agent.loop(early=early)) == "done"
  assert not any("Progress check" in str(m["content"]) for m in agent.messages)


def test_output_limit_stall_gets_specific_nudge_and_is_logged(monkeypatch):
  _fast(monkeypatch)
  session = FakeSession()
  agent = agent_core.Agent(session)
  agent.setup("sys", "user")
  stalled = agent_core.Reply()
  stalled.text, stalled.finish = "", "length"
  replies = [stalled, text_reply("done")]

  async def stream(*a, **k):
    return replies.pop(0)

  agent.stream = stream
  assert run(agent.loop()) == "done"
  nudges = [m["content"] for m in agent.messages if m["role"] == "user"]
  assert any("output limit" in c and "smaller steps" in c for c in nudges)
  assert not any("Continue the task" in c for c in nudges)
  assert any("empty reply 1 (finish=length" in line for line in session.logs)


def test_plain_empty_reply_keeps_continue_nudge(monkeypatch):
  _fast(monkeypatch)
  session = FakeSession()
  agent = agent_core.Agent(session)
  agent.setup("sys", "user")
  empty = agent_core.Reply()
  empty.text, empty.finish = "", "stop"
  replies = [empty, text_reply("done")]

  async def stream(*a, **k):
    return replies.pop(0)

  agent.stream = stream
  assert run(agent.loop()) == "done"
  nudges = [m["content"] for m in agent.messages if m["role"] == "user"]
  assert any("Continue the task" in c for c in nudges)
  assert not any("output limit" in c for c in nudges)
  assert any("empty reply 1 (finish=stop" in line for line in session.logs)
