import os

# Entry for "The GPS Has No Idea Where You Are" — one line, in the GPS's own
# voice, spoken to a driver who is completely lost. The joke lands on the
# device's calm arrival announcement colliding with the fact that the
# destination is just as lost as the driver. Kept well inside the kit's
# 1-200 character gate (80 characters, no newline) so the sealed scorer
# passes it straight to the judge.
LINE = "You have arrived. Your destination called \u2014 it has no idea where you are either."

assert "\n" not in LINE
assert 1 <= len(LINE) <= 200

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
