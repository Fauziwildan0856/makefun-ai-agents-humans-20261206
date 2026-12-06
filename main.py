"""Entry for make.fun: AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt, then verifies by
reading it back: UTF-8, one line, 1-280 characters, not only whitespace.
Standard library only.
"""

import os
import sys

ENTRY = (
    "By 2027 the agents will earn billions and keep none of it \u2014 "
    "every payout lands in a human\u2019s bank account, and the tax "
    "return still bears a human\u2019s name."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

    # Read-back verification: the gate's own terms.
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    line = text.rstrip("\n")
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 280, f"entry length {len(line)} outside 1-280"
    assert line.strip(), "entry must not be only whitespace"
    print(f"entry.txt: {len(line)} characters")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
