"""Unit tests for the model-free helpers. Run: python -m pytest tests"""

import json
import os
import subprocess
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import deliverables  # noqa: E402


def test_extracts_output_files_and_skips_inputs():
  text = (
      "Review the soil report at /app/files/specs/soil.pdf. Save your solution"
      " to /app/files/hall/output/solution.py and package everything as"
      " /filesystem/proj__blind/output/submission.zip."
  )
  t = deliverables.extract(text)
  paths = [x.path for x in t.items]
  assert "/app/files/hall/output/solution.py" in paths
  assert "/filesystem/proj__blind/output/submission.zip" in paths
  assert all(x.kind == "file" for x in t.items)


def test_output_folder_and_forbidden_paths():
  t = deliverables.extract(
      "Write the memo into /app/output/ . Do not read /tests/test_x.py."
  )
  assert [(x.path, x.kind) for x in t.items] == [("/app/output/", "dir")]


def test_input_only_path_is_not_a_target():
  t = deliverables.extract("The drawings are in /app/files/drawings/A101.pdf.")
  assert t.items == []


def _run_check(paths):
  cmd = deliverables.check_command(paths)
  return subprocess.run(["bash", "-c", cmd], capture_output=True, text=True).stdout


def test_check_detects_missing_bad_and_good(tmp_path):
  good_zip = tmp_path / "out" / "submission.zip"
  good_zip.parent.mkdir()
  with zipfile.ZipFile(good_zip, "w") as z:
    z.writestr("report.md", "# ok")
  bad_py = tmp_path / "solution.py"
  bad_py.write_text("def f(:\n")
  missing = tmp_path / "missing.xlsx"
  paths = [str(good_zip), str(bad_py), str(missing)]
  targets = deliverables.Targets(
      [deliverables.Target(p, "file") for p in paths]
  )
  report = _run_check(paths)
  rows = {r["path"]: r for r in json.loads(report.strip().splitlines()[-1])}
  assert "problem" not in rows[str(good_zip)]
  found = deliverables.problems(report, targets)
  assert any("solution.py" in p and "SyntaxError" in p for p in found)
  assert any("missing.xlsx: missing" in p for p in found)
  assert len(found) == 2


def test_alternative_locations_count_once(tmp_path):
  real = "/filesystem/x/output/submission.zip"
  alt = "/filesystem/filesystem/x/output/submission.zip"
  targets = deliverables.Targets(
      [deliverables.Target(real, "file"), deliverables.Target(alt, "file")]
  )
  report = json.dumps([{"path": real, "size": 10}, {"path": alt, "problem": "missing"}])
  assert deliverables.problems(report, targets) == []


def test_relative_output_paths_resolve_against_workdir():
  text = (
      "Expected output\n"
      "One self-contained Python script at output/solution.py that builds the"
      " model and writes one IFC4 file to sys.argv[1] (default output/model.ifc)."
      " Write a small JSON file next to the IFC (output/reconciliation.json)."
      " The drawings are in drawings/A-101.pdf and project/output_notes.txt."
  )
  t = deliverables.extract(text, "/app/files/hall_b")
  assert [x.path for x in t.items] == [
      "/app/files/hall_b/output/solution.py",
      "/app/files/hall_b/output/model.ifc",
      "/app/files/hall_b/output/reconciliation.json",
  ]
  # without a workdir, relative paths are ignored (old behaviour)
  assert deliverables.extract(text).items == []


def test_relative_and_absolute_mentions_do_not_duplicate():
  text = "Save /work/output/report.pdf (that is, output/report.pdf)."
  t = deliverables.extract(text, "/work")
  assert [x.path for x in t.items] == ["/work/output/report.pdf"]


def test_relative_mention_of_absolute_target_adds_nothing():
  # workdir is a parent of the project folder: the relative mention must not
  # create a second, wrong target at /filesystem/output/submission.zip
  text = ("Write the package to /filesystem/proj__blind/output/submission.zip."
          " The output/submission.zip must contain the register.")
  t = deliverables.extract(text, "/filesystem")
  assert [x.path for x in t.items] == [
      "/filesystem/proj__blind/output/submission.zip"]
