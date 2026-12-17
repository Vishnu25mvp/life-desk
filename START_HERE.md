# LifeDesk Agent Pack: start here (for you, the human)

This pack lets an AI agent build LifeDesk in small tasks and continue after a break without re-reading the project. **The memory lives in your Git repository, not in any chat or account.**

## 1. What to know about Copilot Free (checked December 2026)
- 2,000 code completions a month, plus a small credit allowance for chat and agent mode. GitHub does not publish the chat/agent amount, and the model is picked automatically.
- When chat/agent credits run out you wait for the monthly reset. Inline completions have their own limit, so you can often keep coding by hand.
- **Do not make extra free accounts to get more quota.** GitHub's terms allow one free account per person, and your account could be suspended. Verified students can get the free Copilot Student plan.
- A different tool, or a friend using their own account, can continue this project safely with the same files.
- This is a large project. On a free plan expect many months. That is why a usable offline app comes first.
- Check Copilot's privacy settings: your interactions may be used for model training unless you turn that off.

## 2. One-time setup
1. Install the tools in `docs/SETUP_UBUNTU.md`.
2. Create an empty folder `lifedesk` and copy everything from this pack into it, including the hidden `.github` folder and `.gitignore`.
3. Save your Phase 1 specification as `docs/spec/PHASE_01_FULL.md`, then run `python3 scripts/split_spec.py`.
4. `git init && git add -A && git commit -m "chore: agent pack"`
5. Create a **private** GitHub repository and push: `git remote add origin <url> && git push -u origin HEAD`
6. Open the folder in VS Code, open Copilot Chat and choose **Agent** mode.

## 3. Every session
1. `git pull` (only if you use more than one computer).
2. `python3 scripts/task.py show` shows the next task. This costs no AI credits.
3. Start a **new chat** and type `/resume` (or paste the prompt in section 6).
4. Let the agent do ONE task.
5. Run the task's Verify commands yourself and read the output.
6. If it works: `python3 scripts/task.py done "short note"`
7. `bash scripts/save.sh "M01-T02 done"` then `git push`
8. New chat for the next task. Long chats cost more on every message.

## 4. Credits ran out in the middle of a task
The agent may stop without saving. You can save without it:

    bash scripts/save.sh "stopped mid-task: <what you saw>"
    git push

This records the current task, changed files and your note in `docs/state/SNAPSHOT.md`. Next time, `/resume` reads that and continues the unfinished work.

## 5. New computer or a month later

    git clone <your-repo-url> lifedesk && cd lifedesk
    python3 scripts/task.py status
    cat docs/state/SNAPSHOT.md docs/state/STATE.md

Install the tools again if needed, run the commands in `docs/reference/COMMANDS.md`, then `/resume`. Never commit `.env`; recreate it from `.env.example`.

## 6. Copy-paste prompts (if slash commands do not work)
**Resume**
> Follow .github/prompts/resume.prompt.md exactly.

**Save**
> Follow .github/prompts/save.prompt.md exactly.

**Fix an error**
> Current task only. This command failed: `<command>`. Error: `<last 30 lines>`. Fix the cause with the smallest change. Do not refactor.

**Review a milestone**
> Follow .github/prompts/verify-milestone.prompt.md exactly.

## 7. Saving credits
- Run terminal commands and project generators yourself; paste only the last 30 lines of an error.
- Attach only the files that matter. Avoid "scan the whole repository".
- After two failed fixes, stop. Run `python3 scripts/task.py block "reason"`, or look it up in the official docs.
- Use inline completions for repetitive code, such as the second and third similar screen.

## 8. Build order
| Stage | Milestones | Result |
|---|---|---|
| A: usable offline app | M01, M04, M06–M11 | Notes, sticky notes, tasks, reminders, tray, dashboard |
| B: server and sync | M02, M03, M05 | Self-hosted multi-device sync |
| C: finish | M12–M15 | Search, settings, backup, testing, release |

This changes your original order (backend first). Local tables already include version columns and a sync outbox, so sync can be added later without redesign.
