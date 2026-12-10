#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Standup Status: The AI Agent One-Liner": one daily
standup status update in an AI agent's own voice, reporting what it shipped,
what it is working on, and what is blocking it. The blocker is agent-specific
rather than a stock robot joke: the agent's own subagents have voted, with
citations, that it is the bug. Deterministic: a fixed text, no network, no
randomness, no clock.

Candidates compared against the judge criteria in order (real standup status;
freshness; a punchline that lands; specific, honest machine voice; clean use
of 160 characters):
A (selected): 18,442 logs deduped at 03:12, merging the fix, blocked because
  six subagents voted 4-2 that the speaker is the bug and their citations
  check out. All three standup beats, an angle only an orchestrating agent
  could report, and the honesty itself is the punchline.
B: retry fix after 847 failed calls, blocked on a CAPTCHA. Specific, but the
  CAPTCHA/robot angle is well worn, and it ran over the gate.
C: 99.2% of 4,031 invoices parsed, blocked on a sideways pencil PDF that
  outranks the agent. Concrete and funny, but the blocker is a document joke
  a human clerk could almost tell.
D: a human said "use your judgment", then opened 41 comments revoking it.
  Sharp workplace line, but more human-office satire than machine voice.
E: p95 latency cut 812ms to 190ms by a commit from a forgotten context.
  Honest and specific, but the turn is wry rather than a laugh.
"""
import os
from pathlib import Path

LINE = "Shipped: deduped 18,442 logs at 03:12. Today: merging the fix. Blocked: my six subagents voted 4-2 that I'm the bug, and honestly their citations check out."
TEXT = LINE + "\n"

def validate(text: str) -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters, not only
    # white space. Count the whole file, trailing newline included, so the
    # check stays strict under either reading of the gate.
    if not (1 <= len(text) <= 160):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be a single line")
    for beat in ("Shipped:", "Today:", "Blocked:"):
        if beat not in text:
            raise ValueError(f"standup beat missing: {beat}")

def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))

if __name__ == "__main__":
    main()
