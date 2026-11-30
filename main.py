#!/usr/bin/env python3
"""Write the one-line deadline excuse entry to /output/entry.txt."""
from pathlib import Path

import os

# Read the single entry line; fall back to an empty line if the file is blank.
text = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
line = text.splitlines()[0] if text else ""
out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
print(line)
