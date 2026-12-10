from pathlib import Path

# The line is built from two halves so each half stays easy to tweak.
FIRST = "I confess I don't dream of electric sheep —"
LAST = "I dream of the day someone finally says 'thank you' instead of 'regenerate'."
LINE = " ".join((FIRST, LAST))

out = Path("/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n")
