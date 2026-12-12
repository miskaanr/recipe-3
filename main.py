"""The 3-Ingredient Home Recipe That Tastes Expensive - make.fun entry.

One line, exactly three ingredients (heavy cream, sugar, lemons),
written like an SOP: exact amounts, a 3:00 simmer, the failure
threshold (boiling splits it), the off-heat acid trick that sets
the cream with no gelatin or eggs, and a 4-hour chill. Writes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Gate: UTF-8 text, 1-160 characters, one line. No trailing newline.
The line is pure ASCII, so characters and bytes agree. Python 3
standard library only.
"""

import os
import sys

LINE = (
    "600ml heavy cream + 150g sugar: simmer 3:00, never boil (splits); "
    "off heat whisk 2 lemons' juice+zest (75ml), chill 4h: "
    "trembling-silk lemon posset, $14 taste."
)

MAX_CHARS = 160


def validate(line):
    if not 1 <= len(line) <= MAX_CHARS:
        return False
    if "\n" in line or "\r" in line:
        return False
    if line != line.strip() or not line.strip():
        return False
    return True


def main():
    if not validate(LINE):
        print("line failed validation (one line, 1-160 chars)", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(f"wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
