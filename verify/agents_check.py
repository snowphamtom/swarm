#!/usr/bin/env python3
"""Run every command in the ```sh agents-check block of AGENTS.md; fail if any exits non-zero.

Keeps the guidance file honest: a command written for agents must still work.
Stdlib only. The ledger goes to a throwaway temp dir unless REFUSAL_SWARM_DATA is already set.
"""
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent


def commands(text):
    out, inside = [], False
    for line in text.splitlines():
        s = line.strip()
        if not inside and s.startswith("```") and "agents-check" in s:
            inside = True
        elif inside and s.startswith("```"):
            inside = False
        elif inside and s and not s.startswith("#"):
            out.append(s)
    return out


def main():
    cmds = commands((ROOT / "AGENTS.md").read_text(encoding="utf-8"))
    if not cmds:
        print("FAIL: no agents-check block in AGENTS.md")
        return 1
    env = dict(os.environ)
    env.setdefault("REFUSAL_SWARM_DATA", tempfile.mkdtemp(prefix="agents_check_"))
    bad = 0
    for c in cmds:
        rc = subprocess.run(c, shell=True, cwd=ROOT, env=env,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode
        print(f"[{'OK' if rc == 0 else 'FAIL'}] exit={rc}  {c}")
        bad += rc != 0
    print(f"{len(cmds) - bad}/{len(cmds)} AGENTS.md commands exit 0")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
