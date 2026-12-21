"""The agent survives sustained 429s and never crashes on a dead model."""

import asyncio
import os
import sys

import httpx2 as httpx
import openai

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import agent_core  # noqa: E402


class FakeSession:
  workdir = "/tmp"
  limits = {}
  mcp_servers = []
  final_message = ""

  def __init__(self):
    self.logs = []

  def time_left(self):
    return 3600.0

  async def log(self, text):
    self.logs.append(text)

  async def usage(self, *a):
    pass


def rate_limit():
  req = httpx.Request("POST", "http://x/v1/chat/completions")
  resp = httpx.Response(429, request=req, headers={"retry-after": "0"})
  return openai.RateLimitError("Resource exhausted", response=resp, body=None)


def make_reply(text):
  r = agent_core.Reply()
  r.text, r.finish = text, "stop"
  return r


def run(coro):
  return asyncio.run(coro)


def test_retries_past_old_limit_then_succeeds(monkeypatch):
  monkeypatch.setattr(agent_core, "RETRY_WAITS", (0.01,))
  monkeypatch.setattr(agent_core, "RETRY_CAP_SEC", 0.02)
  sleeps = []
  real_sleep = asyncio.sleep

  async def fast_sleep(s):
    sleeps.append(s)
    await real_sleep(0)

  monkeypatch.setattr(agent_core.asyncio, "sleep", fast_sleep)
  agent = agent_core.Agent(FakeSession())
  agent.setup("sys", "user")
  calls = {"n": 0}

  async def stream(*a, **k):
    calls["n"] += 1
    if calls["n"] <= 8:  # more failures than the old 5-retry schedule allowed
      raise rate_limit()
    return make_reply("done: report at /app/out.md")

  agent.stream = stream
  assert run(agent.loop()) == "done: report at /app/out.md"
  assert calls["n"] == 9 and len(sleeps) == 8


def test_dead_model_returns_summary_instead_of_raising(monkeypatch):
  monkeypatch.setattr(agent_core, "MAX_RETRIES", 3)
  monkeypatch.setattr(agent_core, "RETRY_WAITS", (0,))
  monkeypatch.setattr(agent_core, "RETRY_CAP_SEC", 0)
  real_sleep = asyncio.sleep

  async def fast_sleep(s):
    await real_sleep(0)

  monkeypatch.setattr(agent_core.asyncio, "sleep", fast_sleep)
  session = FakeSession()
  agent = agent_core.Agent(session)
  agent.setup("sys", "user")

  async def stream(*a, **k):
    raise rate_limit()

  agent.stream = stream
  out = run(agent.loop())
  assert "deliverables" in out
  assert any("model unavailable" in line for line in session.logs)
