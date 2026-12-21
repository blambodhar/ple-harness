"""Prompt templates format cleanly and carry the premise-propagation rules."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import prompts  # noqa: E402


def _system():
  return prompts.SYSTEM.format(workdir="/filesystem", mcp="", minutes=360)


def _review():
  return prompts.REVIEW_SYSTEM.format(workdir="/filesystem")


def test_templates_format_without_stray_braces():
  assert "{" not in _system() and "}" not in _system()
  assert "{" not in _review() and "}" not in _review()
  for name, kw in [("GATE", {"problems": "- x"}), ("EARLY", {"problems": "- x"}),
                   ("WARN", {"budget": "10 turns", "problems": ""}),
                   ("WARN_PROBLEMS", {"problems": "- x"}),
                   ("RESCUE", {"problems": "- x", "turns": 10})]:
    getattr(prompts, name).format(**kw)


def test_engineer_propagates_premise_changing_findings():
  s = _system()
  assert "Propagate premise-changing findings" in s
  # it must reach every place a stale premise survives, not only the summary
  for where in ("table", "carry-forward", "acceptance", "recommendation", "summary"):
    assert where in s.split("Propagate premise-changing findings", 1)[1][:700]
  # placed inside the verification rule, before the budget line
  assert s.index("Propagate premise-changing findings") < s.index("Budget:")


def test_reviewer_treats_stale_premise_as_blocking_and_orders_substance_first():
  r = _review()
  assert "Premise propagation (blocking)" in r
  rule = r.split("Premise propagation (blocking)", 1)[1][:600]
  assert "invalidated premise" in rule and "quoting it" in rule
  # the premise check sits with the substantive checks, before the method and objective items
  assert r.index("Premise propagation") < r.index("4. Engineering correctness")
  # formatting/date/citation fixes come after substantive problems in the reply
  assert "before any formatting, date, citation or page-numbering issue" in r


def test_prompt_lengths_stay_bounded():
  # every word is re-sent each turn; keep growth deliberate
  assert len(_system().split()) < 1400
  assert len(_review().split()) < 700
