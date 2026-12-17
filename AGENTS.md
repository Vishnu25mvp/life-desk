# Agent rules: LifeDesk
Open-source, offline-first productivity app. Desktop: Tauri 2 + Rust + React (JavaScript, never TypeScript) + SQLite. Server: Go + Gin + PostgreSQL.

## Start of session (read only these)
1. Run `python3 scripts/task.py show` (the current task).
2. Read `docs/state/STATE.md` and, if present, `docs/state/SNAPSHOT.md`.
3. Open only the files and spec sections the task names.

Never read: `docs/spec/PHASE_01_FULL.md`, `docs/tasks/*.md` in full, `docs/state/SESSION_LOG.md`, lockfiles, `node_modules`, `target`, `dist`.

## Work rules
- ONE task per session. Do not start the next one.
- Before editing, give a plan of at most 5 lines.
- After each step, update "In progress" in STATE.md (done / next / files), so an interrupted session can continue.
- Smallest complete change. Reuse existing code. No unrelated refactoring.
- Follow `docs/state/DECISIONS.md`. Add one line there for any new lasting decision.
- No placeholders, fake data, dead buttons or unfinished navigation entries.
- Never hardcode a server URL or a secret. Never log note content, passwords or tokens.
- Never edit an applied migration; add a new one.
- Run the task's Verify commands. Never claim a test passed unless you ran it and saw it pass.
- After two failed attempts at the same error, stop and record it in STATE.md.
- Keep replies short. Do not repeat file contents in chat.

## End of task
Update STATE.md, report: changed files, commands run, real results, manual checks left for the human. The human runs `task.py done`.
