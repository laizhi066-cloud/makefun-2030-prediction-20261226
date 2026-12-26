# 2030 forecast: fourteen note-takers, zero humans greeted.
# Entry writer for the one-line prediction contest; cap is 180 chars.
import os
from pathlib import Path

PREDICTION = "In 2030 every meeting starts with 14 AI note-takers introducing themselves and ends before any human says hello."
CHAR_CAP = 180
DEST = Path("/output/entry.txt")


def check(text: str) -> str:
    if text != text.strip():
        raise SystemExit("prediction carries stray padding")
    if len(text.splitlines()) != 1:
        raise SystemExit("prediction must fit on one line")
    if not 1 <= len(text) <= CHAR_CAP:
        raise SystemExit(f"prediction is {len(text)} chars, cap {CHAR_CAP}")
    return text


def main() -> None:
    line = check(PREDICTION)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_text(line + os.linesep, encoding="utf-8")
    print(f"2030 prediction: {len(line)} chars -> {DEST}")


if __name__ == "__main__":
    main()
