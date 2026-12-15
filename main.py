#!/usr/bin/env python3
"""Print the one-line status entry for Quick Fix, Three Days Later."""

STATUS = (
    "Day 3 update: quick fix complete \u2014 I replaced the faulty part, "
    "then everything that had ever met it. \u2705"
)


def main() -> None:
    print(STATUS)
    try:
        import os

        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(STATUS + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
