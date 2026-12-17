#!/usr/bin/env python3
"""Split docs/spec/PHASE_01_FULL.md into one file per numbered '# N.' section."""
import re, pathlib, sys
spec = pathlib.Path(__file__).resolve().parent.parent / "docs/spec"
source = spec / "PHASE_01_FULL.md"
if not source.exists():
    sys.exit(f"Save your specification as {source} first.")
text = source.read_text(encoding="utf-8")
text = text[max(text.find("# 1. AI developer instructions"), 0):]
parts = re.split(r"(?m)^(?=# \d+\. )", text)
count = 0
for part in parts:
    m = re.match(r"# (\d+)\. ", part)
    if m:
        # The first occurrence wins: later chat sections reuse numbers 5 to 8.
        target = spec / f"S{int(m[1]):02d}.md"
        if int(m[1]) <= 40 and not target.exists():
            target.write_text(part.split("\n# 5. How users")[0], encoding="utf-8")
            count += 1
print(f"Wrote {count} section files in {spec}")
