#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

Entry for the make.fun bounty "AI Agents or Humans: Who Earns More?"
($$2, https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run.
"""

import os
from pathlib import Path

LINE = 'By the end of 2027, AI agents earn more than humans — they work 24/7, never sleep, and bill by the millisecond while humans still charge by the hour.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
