"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice for a brand-new AI agent on its first day at work
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: don't call anything done until a check proves it. A green test is
the only applause that counts on day one.
"""

import os

LINE = (
    "Before you call anything done, run the check that proves it "
    "\u2014 a green test is the only applause that counts on day one."
)


def _check(text: str) -> None:
    assert 1 <= len(text) <= 140, f"gate 1-140 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    assert text.startswith("Before you"), "entry must open with the advice"
    assert "green test" in text, "entry must name the proof"


def main() -> None:
    _check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
