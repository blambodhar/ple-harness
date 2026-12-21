"""Targets that still hold the task's starting stub are reported as problems."""

import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import deliverables  # noqa: E402


def _check(paths):
  # the same command the gate runs in the task container
  cmd = deliverables.check_command(paths)
  return subprocess.run(["sh", "-c", cmd], capture_output=True, text=True).stdout


def _targets(*paths):
  return deliverables.Targets(
      [deliverables.Target(p, "dir" if p.endswith("/") else "file") for p in paths]
  )


def test_unchanged_stub_file_is_a_problem(tmp_path):
  stub = tmp_path / "output" / "solution.py"
  stub.parent.mkdir()
  stub.write_text("# TODO: replace this stub\n")
  targets = _targets(str(stub))
  baseline = deliverables.fingerprints(_check([str(stub)]))
  assert str(stub) in baseline

  found = deliverables.problems(_check([str(stub)]), targets, baseline)
  assert found and "unchanged since the task started" in found[0]

  stub.write_text("def solve():\n  return 42\n")
  assert deliverables.problems(_check([str(stub)]), targets, baseline) == []


def test_new_file_is_never_flagged_unchanged(tmp_path):
  out = tmp_path / "submission.zip"
  targets = _targets(str(out))
  baseline = deliverables.fingerprints(_check([str(out)]))
  assert baseline == {}  # missing at start: nothing to compare against
  import zipfile
  with zipfile.ZipFile(out, "w") as z:
    z.writestr("a.txt", "x")
  assert deliverables.problems(_check([str(out)]), targets, baseline) == []


def test_output_folder_needs_new_or_changed_files(tmp_path):
  folder = tmp_path / "output"
  folder.mkdir()
  (folder / "README.txt").write_text("put your files here\n")
  path = str(folder)
  targets = _targets(path + "/")
  baseline = deliverables.fingerprints(_check([path]))
  found = deliverables.problems(_check([path]), _targets(path), baseline)
  assert found and "unchanged" in found[0]

  (folder / "result.csv").write_text("a,b\n1,2\n")
  assert deliverables.problems(_check([path]), _targets(path), baseline) == []
  assert targets.items  # (dir target form parses too)


def test_no_baseline_keeps_old_behaviour(tmp_path):
  f = tmp_path / "memo.json"
  f.write_text("{}")
  assert deliverables.problems(_check([str(f)]), _targets(str(f))) == []
