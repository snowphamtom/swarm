<!-- Guidance for AI coding agents. Patterns adopted (written fresh, not copied):
     - authority/boundaries + progressive disclosure: agentskills/agentskills (Apache-2.0) AGENTS.md, commit 83021e2be457a9b6679148719c1f6074f0ad975e
     - nested AGENTS.md, closest file wins: code-yeongyu/pi-nested-agents-md (MIT), commit 2b2652f0123b36450150e9a653f4f23ed9223228
     See CREDITS.md. -->
# AGENTS.md — swarm

Stdlib-only Python refusal swarm: verifier genomes, a unanimous-pass judge, a hash-chained ledger, and two bots (`bots/`) that run it. Fail-closed.

## Authority
- `verify/ci_assert.py` is authoritative for measured behavior. README tables summarise it; if they disagree, the script wins and the README gets fixed.
- `verify/AGENTS.md` adds rules for that folder. When you edit a file, read the closest `AGENTS.md` above it too (outermost first).

## Commands (run from repo root, Python 3.12+)
Every command below was run on 2026-12-15 CT and exited 0. `python3 verify/agents_check.py` re-runs this block so it can't go stale. Run it before every commit. It isn't wired into `swarm-ci` yet.

```sh agents-check
python3 verify/ci_assert.py
python3 refusal_swarm.py verify-chain
python3 verify/verify_new_materials.py
python3 -m py_compile refusal_swarm.py agent_gate.py bots/flow_overseer.py bots/swarm_lead.py verify/ci_assert.py verify/verify_new_materials.py verify/agents_check.py
```

The ledger lives in `$REFUSAL_SWARM_DATA` (default `~/refusal_swarm_data`). Point it at a temp dir when testing so you don't write into a shared home folder:
`REFUSAL_SWARM_DATA=$(mktemp -d) python3 verify/ci_assert.py`

## Before you commit
1. `python3 verify/agents_check.py` exits 0 (runs the block above).
2. No new dependencies — stdlib only.
3. `reports/` is written by the nightly workflow; don't hand-edit past reports.

## Rules
- Never open, read, or commit `.env` files or any file named `SECRETS.md`. No keys or tokens in code, logs, or reports.
- Don't edit files in `data/`; they are fixed inputs that the checks recompute.
- Keep claims measured: state what a check printed, label it, and don't round a REFUSE into a pass.
