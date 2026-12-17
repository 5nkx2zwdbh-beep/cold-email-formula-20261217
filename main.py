#!/usr/bin/env python3
"""Cold email formula for any product, at most 1000 characters. Hand-written 2026-12-17; verified locally against the brief."""
import os
from pathlib import Path

TEXT = "SUBJECTS: [First name], quick idea for [Company] / Saw [specific win] - one gap / 15 min to fix [pain]?\nOPENER: Hi [First name] - noticed [Company] just [specific trigger: launch, hire, award]. Teams at that stage usually hit [pain] right after.\nPITCH: [Product] helps [role] get [outcome] in [timeframe], without [usual hassle]. [Peer company] saw [number] in [period].\nCTA: Worth a 15-minute look Thursday, or should I send the 2-minute teardown instead?\nFOLLOW-UP (day 3): Floating this up, [First name] - if [pain] is not a priority, reply 'later' and I will check back next quarter."


def main():
    assert len(TEXT) <= 1000
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
