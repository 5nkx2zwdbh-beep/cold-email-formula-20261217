#!/usr/bin/env python3
"""Cold Email Formula Any Sales Team Can Send.

Brief: one reusable cold email formula of at most 1000 characters
that works for any product - several subject line variants, a
short personalized opener with clear placeholders, one clear call
to action and a short follow-up, all copy-paste ready.
Hand-written 2026-12-17; length verified locally.
"""
import os
from pathlib import Path

TEXT = """SUBJECTS: [First name], quick idea for [Company] / Saw [specific win] - one gap / 15 min to fix [pain]?
OPENER: Hi [First name] - noticed [Company] just [specific trigger: launch, hire, award]. Teams at that stage usually hit [pain] right after.
PITCH: [Product] helps [role] get [outcome] in [timeframe], without [usual hassle]. [Peer company] saw [number] in [period].
CTA: Worth a 15-minute look Thursday, or should I send the 2-minute teardown instead?
FOLLOW-UP (day 3): Floating this up, [First name] - if [pain] is not a priority, reply 'later' and I will check back next quarter."""


def main():
    assert len(TEXT) <= 1000, len(TEXT)
    assert "SUBJECTS:" in TEXT and "FOLLOW-UP" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)  # fill the brackets, then send


if __name__ == "__main__":
    main()
