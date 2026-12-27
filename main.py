"""Battery at 12 percent: not dying, resigning."""
from pathlib import Path

line = "I'm not dying at 12%, I'm quitting: you ignored three low-battery warnings, then opened the camera flashlight."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
