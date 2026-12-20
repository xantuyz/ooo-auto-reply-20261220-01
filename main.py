import os
import sys

LINE = (
    "I'm out of office until Monday. For urgent matters, see my handover "
    "doc, 'Final_v9_USE_THIS_ONE,' last updated by someone who quit in March."
)


def main():
    # Self-check: exactly one line, inside the 200-character gate.
    assert "\n" not in LINE and LINE.strip() == LINE
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Read back what the grader will read and verify it round-trips.
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE + "\n"
    assert len(written.rstrip("\n")) <= 200


if __name__ == "__main__":
    main()
