#!/usr/bin/env python3
"""Task tracker. status | show [ID] | done [note] | block <reason> | unblock <ID>"""
import json, re, sys, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
STATE = ROOT / "docs/state/progress.json"
ORDER = "01 04 06 07 08 09 10 11 02 03 05 12 13 14 15".split()

def tasks():
    out = {}
    for m in ORDER:
        text = (ROOT / f"docs/tasks/M{m}.md").read_text(encoding="utf-8")
        for block in re.split(r"(?m)^(?=### M\d\d-T\d\d|## Checkpoint)", text):
            found = re.match(r"### (M\d\d-T\d\d)", block)
            if found:
                out[found[1]] = block.strip()
    return out

def main():
    all_tasks = tasks()
    state = json.loads(STATE.read_text())
    cmd, arg = (sys.argv[1] if len(sys.argv) > 1 else "show"), " ".join(sys.argv[2:])
    current = next((t for t in all_tasks if t not in state["done"] and t not in state["blocked"]), None)
    if cmd == "status":
        print(f"Done {len(state['done'])}/{len(all_tasks)}. Current: {current}")
        for tid, why in state["blocked"].items():
            print(f"Blocked {tid}: {why}")
    elif cmd == "show":
        tid = arg or current
        print(all_tasks.get(tid, "No runnable task. Run: task.py status"))
    elif cmd in ("done", "block") and current:
        if cmd == "done":
            state["done"].append(current)
        elif arg:
            state["blocked"][current] = arg
        else:
            sys.exit("Give a reason.")
        STATE.write_text(json.dumps(state, indent=1))
        with open(ROOT / "docs/state/SESSION_LOG.md", "a") as log:
            log.write(f"- {datetime.date.today()} {cmd} {current} {arg}\n")
        print(f"{cmd}: {current}")
    elif cmd == "unblock" and arg in state["blocked"]:
        del state["blocked"][arg]
        STATE.write_text(json.dumps(state, indent=1))
        print("unblocked", arg)
    else:
        sys.exit(__doc__)

main()
