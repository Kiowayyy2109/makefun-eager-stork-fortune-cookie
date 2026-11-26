import os

LINE = "You will find the bug in production on a Friday. It was you. It was always you."

LIMIT = 120
if len(LINE) != 79 or len(LINE) > LIMIT:
    raise SystemExit(f"line must be 79 chars, got {len(LINE)}")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# A fortune, not a lecture: short, specific, and a little cruel.
