"""Write the 3AM commit message entry to /output/entry.txt.

Reads the output path from ENTRY_OUTPUT (default /output/entry.txt),
validates the line against the gate, and writes it as UTF-8 with no
trailing newline so the file holds exactly the commit message.
"""

import os

COMMIT_MESSAGE = (
    "fix: reverted my 2am fix, it was the bug all along; "
    "past me, please stop coding at 2am"
)

MAX_LENGTH = 139


def output_path() -> str:
    """Return the entry output path from the environment."""
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate(line: str) -> None:
    """Raise unless the line passes the competition gate."""
    stripped = line.strip()
    length = len(line)
    if not stripped:
        raise ValueError("entry must not be only whitespace")
    if length > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (length, MAX_LENGTH)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def write_entry(path: str, line: str) -> None:
    """Write the validated line to path, creating parents as needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)


def main() -> None:
    line = COMMIT_MESSAGE
    validate(line)
    write_entry(output_path(), line)


if __name__ == "__main__":
    main()
