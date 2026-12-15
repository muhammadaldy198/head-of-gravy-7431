"""Write the bathroom-mirror note entry as a single UTF-8 line."""
import os
import sys

LINE = "Mum made you Head of Christmas Gravy. I told her you'd insisted. x"
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(line: str) -> str:
    if not 1 <= len(line) <= 140 or not line.strip() or "\n" in line:
        raise ValueError("entry must be one line of 1 to 140 characters")
    return line


def main() -> int:
    path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(LINE) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
