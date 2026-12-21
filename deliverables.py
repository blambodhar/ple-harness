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

"""Deterministic (model-free) helpers: deliverable paths, recon, checks.

Nothing here knows about any particular task. Paths come from parsing the task
instruction; checks look only at file formats. Grader and reference folders are
never listed or read.
"""

from __future__ import annotations

import json
import re
import shlex
from dataclasses import dataclass, field

# Folders a harness must never inspect (graders, reference solutions, logs).
FORBIDDEN = ("/tests", "/solution", "/logs", "/oracle", "/verifier")

# An absolute POSIX path in running text.
PATH_RE = re.compile(r"(?<![\w.:/])(/(?:[\w.@+\-]+/)*[\w.@+\-]*)")
FILE_EXT = re.compile(r"\.[A-Za-z0-9]{1,6}$")
# Words near a path that mark it as something to produce.
OUTPUT_WORDS = re.compile(
    r"\b(save|saved|write|written|writ|submit|submission|deliver|deliverable|"
    r"produce|export|output|place|put|create|generate|package|zip|upload|"
    r"store|return|provide|leave)\w*",
    re.I,
)
OUTPUT_SEGMENT = re.compile(
    r"/(output|outputs|submission|deliverables?|results?|reports?)(/|$)", re.I
)


@dataclass
class Target:
  path: str
  kind: str  # "file" or "dir"
  context: str = ""


@dataclass
class Targets:
  items: list[Target] = field(default_factory=list)

  def files(self) -> list[Target]:
    return [t for t in self.items if t.kind == "file"]

  def render(self) -> str:
    if not self.items:
      return (
          "(no output path was found in the task text: read it closely for"
          " where results must go)"
      )
    return "\n".join(
        f"- {t.path}" + ("  (folder)" if t.kind == "dir" else "")
        for t in self.items
    )


def extract(instruction: str) -> Targets:
  """Finds the output paths a task asks for, in order of first mention."""
  seen: dict[str, Target] = {}
  for m in PATH_RE.finditer(instruction or ""):
    raw = m.group(1).rstrip(".,;:)'\"`")
    if raw.count("/") < 2 or raw.startswith(FORBIDDEN) or "://" in raw:
      continue
    if raw.startswith(("/dev/", "/proc/", "/usr/", "/bin/", "/etc/")):
      continue
    lo, hi = max(0, m.start() - 160), min(len(instruction), m.end() + 80)
    near = instruction[lo:hi]
    is_output = bool(OUTPUT_SEGMENT.search(raw)) or bool(
        OUTPUT_WORDS.search(near)
    )
    if not is_output:
      continue
    if FILE_EXT.search(raw.rsplit("/", 1)[-1]) and not raw.endswith("/"):
      kind = "file"
    elif OUTPUT_SEGMENT.search(raw):
      kind = "dir"
    else:
      continue
    if raw not in seen:
      seen[raw] = Target(raw.rstrip("/") if kind == "file" else raw, kind,
                         " ".join(near.split()))
  return Targets(list(seen.values()))


# ---------------------------------------------------------------------------
# Recon: one shell command that maps the project and the tools available.

RECON_SCRIPT = r"""
set +e
excl='-path /tests -prune -o -path /solution -prune -o -path /logs -prune -o -path /proc -prune -o -path /sys -prune'
echo "## whoami: $(id -un 2>/dev/null) | workdir: $(pwd)"
for root in "$PWD" /app /filesystem /workspace /data /home/user; do
  [ -d "$root" ] || continue
  case " $done " in *" $root "*) continue;; esac
  done="$done $root"
  n=$(find "$root" $excl -o -type f -print 2>/dev/null | grep -v '/\.' | wc -l)
  echo "## $root ($n files)"
  find "$root" -maxdepth 5 \( -path /tests -o -path /solution -o -path /logs -o -name node_modules -o -name '.git' -o -name '__pycache__' -o -name '.venv' -o -name site-packages \) -prune -o \( -type f -o -type d \) -printf '%y %8s  %p\n' 2>/dev/null \
    | grep -v '/\.[^/]*$' | sort -k3 | head -n 220
done
echo "## tools"
for c in python3 pip3 soffice libreoffice pdftotext pdftoppm pdfinfo unzip zip pandoc qpdf tesseract node gcc; do
  p=$(command -v $c 2>/dev/null) && printf '%s ' "$c"
done; echo
python3 - <<'PY' 2>/dev/null
import importlib.util as u, sys
mods = "numpy scipy pandas sympy matplotlib openpyxl xlsxwriter docx pptx reportlab fpdf pypdf PyPDF2 pdfplumber fitz ifcopenshell ezdxf shapely networkx pulp ortools cvxpy pint handcalcs trimesh lxml yaml PIL".split()
print("python", sys.version.split()[0], "| modules:", " ".join(m for m in mods if u.find_spec(m)))
PY
"""


def recon_command() -> str:
  return RECON_SCRIPT


# ---------------------------------------------------------------------------
# Deliverable checks: run in the task container with python3, fall back to ls.

CHECK_PY = r"""
import json, os, sys, zipfile, py_compile
out = []
for p in json.loads(sys.argv[1]):
    r = {"path": p}
    try:
        if not os.path.exists(p):
            r["problem"] = "missing"; out.append(r); continue
        if os.path.isdir(p):
            n = sum(len(f) for _, _, f in os.walk(p))
            r["files"] = n
            if n == 0: r["problem"] = "folder is empty"
            out.append(r); continue
        size = os.path.getsize(p); r["size"] = size
        if size == 0:
            r["problem"] = "file is empty"; out.append(r); continue
        ext = os.path.splitext(p)[1].lower()
        head = open(p, "rb").read(16)
        if ext in (".zip", ".xlsx", ".docx", ".pptx", ".xlsm"):
            with zipfile.ZipFile(p) as z:
                bad = z.testzip()
                names = z.namelist()
                r["entries"] = len(names)
                if bad: r["problem"] = f"corrupt member {bad}"
                elif not names: r["problem"] = "archive is empty"
                elif ext != ".zip" and "[Content_Types].xml" not in names:
                    r["problem"] = "not a valid Office file"
                if ext == ".zip":
                    r["sample"] = names[:40]
                    empty = [i.filename for i in z.infolist() if i.file_size == 0 and not i.is_dir()]
                    if empty: r["warning"] = f"empty members: {empty[:10]}"
        elif ext == ".py":
            py_compile.compile(p, doraise=True)
        elif ext == ".json":
            json.load(open(p))
        elif ext == ".pdf" and not head.startswith(b"%PDF"):
            r["problem"] = "not a PDF"
        elif ext == ".ifc" and b"ISO-10303-21" not in open(p, "rb").read(200):
            r["problem"] = "not an IFC (STEP) file"
    except Exception as e:  # noqa: BLE001
        r["problem"] = f"{type(e).__name__}: {str(e)[:200]}"
    out.append(r)
print(json.dumps(out))
"""


def check_command(paths: list[str]) -> str:
  arg = shlex.quote(json.dumps(paths))
  script = shlex.quote(CHECK_PY)
  fallback = " ".join(shlex.quote(p) for p in paths)
  return (
      f"python3 -c {script} {arg} 2>/dev/null || "
      f"ls -la {fallback} 2>&1"
  )


def problems(report_text: str, targets: Targets) -> list[str]:
  """Turns a check report into human-readable problems (empty if all good)."""
  try:
    report = json.loads(report_text.strip().splitlines()[-1])
  except (ValueError, IndexError):
    # python3 unavailable: judge from `ls` output
    missing = [
        t.path for t in targets.items if "No such file" in report_text
        and t.path in report_text.split("No such file")[0][-400:]
    ]
    return [f"{p}: missing" for p in missing]
  out = []
  alternatives = _alternative_groups(targets)
  ok = {r["path"] for r in report if "problem" not in r}
  for r in report:
    if "problem" not in r:
      continue
    # one of several equivalent locations is enough
    if any(r["path"] in g and ok & g for g in alternatives):
      continue
    out.append(f"{r['path']}: {r['problem']}")
  return out


def _alternative_groups(targets: Targets) -> list[set[str]]:
  """Groups paths that differ only by a repeated leading folder."""
  groups: dict[str, set[str]] = {}
  for t in targets.items:
    key = re.sub(r"^/(\w+)/\1/", r"/\1/", t.path)
    groups.setdefault(key, set()).add(t.path)
  return [g for g in groups.values() if len(g) > 1]
