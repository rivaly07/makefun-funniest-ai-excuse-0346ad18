import os
from pathlib import Path

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(
    'I did finish your report. It\'s 4,001 tokens, my limit is 4,000, so it stops at "In conclusion, your"',
    encoding="utf-8",
)
