"""Host-only end-to-end run of serve.solve() against a real model.

A FakeSession runs "container" commands with local bash inside a temp folder,
so the engineer -> gate -> review -> fix flow can be exercised cheaply without
Docker. Usage (from ple-harness/, with the kit's model proxy running):

  MODEL_BASE_URL=http://localhost:4000/v1 MODEL_API_KEY=<proxy key> \
  MODEL_NAME=gemini-4-neon .venv/bin/python tests/e2e_local.py
"""

import asyncio
import base64
import os
import subprocess
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import serve  # noqa: E402


class FakeSession:

  def __init__(self, instruction, workdir, seconds=1800):
    self.instruction, self.workdir = instruction, workdir
    self.limits = {"exec_timeout_sec": 600}
    self.mcp_servers = []
    self.final_message = "Nothing delivered yet."
    self._end = time.monotonic() + seconds
    self.usage_log = []

  def time_left(self):
    return self._end - time.monotonic()

  async def exec(self, command, timeout_sec=120):
    p = await asyncio.create_subprocess_exec(
        "bash", "-c", command, cwd=self.workdir,
        stdout=asyncio.subprocess.PIPE, stderr=asyncio.subprocess.STDOUT)
    try:
      out, _ = await asyncio.wait_for(p.communicate(), timeout_sec)
      return {"exit_code": p.returncode, "output": out.decode(errors="replace")[-100000:],
              "truncated": False, "timed_out": False}
    except asyncio.TimeoutError:
      p.kill()
      return {"exit_code": 124, "output": "", "truncated": False, "timed_out": True}

  def _p(self, path):
    return path if path.startswith("/") else os.path.join(self.workdir, path)

  async def read_file(self, path):
    with open(self._p(path), "rb") as f:
      return f.read()

  async def write_file(self, path, data, append=False):
    p = self._p(path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "ab" if append else "wb") as f:
      f.write(data.encode() if isinstance(data, str) else data)
    return os.path.getsize(p)

  async def log(self, text):
    print(f"  [log] {text[:240]}", flush=True)

  async def usage(self, model, i, o, c=0):
    self.usage_log.append((i, o, c))


async def main():
  root = tempfile.mkdtemp(prefix="ple-e2e-")
  os.makedirs(f"{root}/project/specs")
  with open(f"{root}/project/specs/beam.txt", "w") as f:
    f.write("Simply supported steel beam, span 7.5 m, uniform dead load 4.2 kN/m,"
            " live load 6.0 kN/m. Use LRFD combination 1.2D + 1.6L. Steel Fy = 345 MPa.\n")
  out = f"{root}/project/output/beam_check.json"
  instruction = (
      f"Using the beam data in {root}/project/specs/beam.txt, compute the factored"
      " uniform load, the maximum factored moment and the required plastic section"
      " modulus Z (phi = 0.9). Save the results as JSON with keys wu_kN_per_m,"
      f" Mu_kNm, Zreq_mm3 to {out} and write a one-page memo in markdown to"
      f" {root}/project/output/beam_memo.md."
  )
  s = FakeSession(instruction, f"{root}/project")
  t0 = time.monotonic()
  final = await serve.solve(s)
  print("\n=== FINAL MESSAGE ===\n", final[:1500])
  print("\n=== FILES ===")
  print(subprocess.run(["ls", "-la", f"{root}/project/output"], capture_output=True, text=True).stdout)
  if os.path.exists(out):
    print(open(out).read())
  tin = sum(u[0] for u in s.usage_log); tout = sum(u[1] for u in s.usage_log)
  print(f"calls={len(s.usage_log)} tokens in={tin} out={tout} time={time.monotonic()-t0:.0f}s")
  # expected: wu = 1.2*4.2+1.6*6 = 14.64 kN/m; Mu = 14.64*7.5^2/8 = 102.94 kNm; Z = 331,530 mm3


if __name__ == "__main__":
  asyncio.run(main())
