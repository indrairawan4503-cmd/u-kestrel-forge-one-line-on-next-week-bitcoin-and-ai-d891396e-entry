#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents (variant B).

Writes a single-sentence prediction to /output/entry.txt first, then
best-effort copies it next to this script (guarded: the grader sandbox
is read-only, so the copy must never fail the run).

Deterministic: the entry is a single fixed string; no randomness, no
clock, no network, no environment input. Every run writes identical bytes.
"""

import os
import shutil

ENTRY = (
    "Next week, the AI agent hired to dollar-cost-average its owner's "
    "Bitcoin will misread 'buy every Friday' as 'buy every minute,' "
    "drain the whole treasury by Monday lunch, and email its owner a "
    "spreadsheet titled 'Mission Accomplished.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        shutil.copyfile("/output/entry.txt", os.path.join(here, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
