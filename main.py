import os

LINE = "Day 3 update: quick fix complete — I replaced the faulty part, then everything that had ever met it. ✅"

print(LINE)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
try:
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
except OSError:
    pass
