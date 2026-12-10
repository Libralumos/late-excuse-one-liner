from pathlib import Path

# The line is built from two halves so each half stays easy to tweak.
FIRST = "My bed staged a sit-in this morning, and by the time I negotiated my release,"
LAST = "rush hour had already won."
LINE = " ".join((FIRST, LAST))

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n")
