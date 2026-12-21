"""The agent is warned once, with deliverable findings, before its budget ends."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import agent_core  # noqa: E402
from test_retry import FakeSession, run  # noqa: E402


def tool_reply(i):
  r = agent_core.Reply()
  r.text, r.finish = "", "tool_calls"
  r.calls = {0: {"id": f"c{i}", "name": "bash", "arguments": '{"command": "true"}',
                 "extra": {}, "function_extra": {}}}
  return r


def text_reply(text):
  r = agent_core.Reply()
  r.text, r.finish = text, "stop"
  return r


def test_warns_once_near_turn_cap(monkeypatch):
  monkeypatch.setattr(agent_core, "WARN_TURNS", 3)
  agent = agent_core.Agent(FakeSession(), max_turns=6)
  agent.setup("sys", "user")
  n = {"i": 0}

  async def stream(*a, **k):
    n["i"] += 1
    return tool_reply(n["i"]) if n["i"] < 5 else text_reply("done")

  async def run_tool(name, args):
    return "ok"

  budgets = []

  async def warn(budget):
    budgets.append(budget)
    return "Budget warning: submission.zip is missing"

  agent.stream = stream
  agent.run_tool = run_tool
  assert run(agent.loop(warn=warn)) == "done"
  assert budgets == ["3 turns and 60 minutes"]  # FakeSession has 3600 s left
  warnings = [m for m in agent.messages if m["role"] == "user" and "Budget warning" in str(m["content"])]
  assert len(warnings) == 1


def test_say_merges_into_trailing_user_message():
  agent = agent_core.Agent(FakeSession())
  agent.setup("sys", "user")
  agent.say("feedback")
  assert agent.messages[-1]["role"] == "user"
  assert agent.messages[-1]["content"].endswith("\n\nfeedback")
  assert [m["role"] for m in agent.messages].count("user") == 1
