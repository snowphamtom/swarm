<!-- Nested guidance (closest-file-wins pattern after code-yeongyu/pi-nested-agents-md, MIT, commit 2b2652f0123b36450150e9a653f4f23ed9223228). Written fresh. See ../CREDITS.md. -->
# AGENTS.md — verify/

Applies on top of the root `AGENTS.md` when you touch files in this folder.

- `ci_assert.py` pins exact measured signatures. Don't change a pinned value to make CI green. Change it only after you re-measure, and put the old value, the new value, and the reason in the commit message.
- `verify_new_materials.py` recomputes everything from `../data/` on its own. Keep it independent and don't import from `refusal_swarm.py`.
- `agents_check.py` runs the `agents-check` block in the root `AGENTS.md`. When you add a command there, run it first.
