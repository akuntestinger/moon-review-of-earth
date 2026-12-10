"""Write the make.fun bounty entry to /output/entry.txt.

Bounty: "One Line: The Moon's Review of Earth"
(https://make.fun/bounty/u-nenkmaulana98-ops-one-line-the-moon-s-review-of-f0bbf32e)

The entry is a single line, exactly 67 characters, no trailing newline.
Python 3 standard library only; deterministic: same bytes every run.
"""

from hashlib import sha256
from pathlib import Path

ENTRY = "I hold your tilt steady, and you still think you stand on your own."

OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def check_entry() -> None:
    """Validate the entry against the bounty gate before writing."""
    try:
        data = ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry is not valid UTF-8: {exc}") from exc
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(
            f"entry must be 1-140 characters, got {len(ENTRY)}"
        )
    if ENTRY.strip() == "":
        raise SystemExit("entry must not be only whitespace")
    if ENTRY.splitlines() != [ENTRY]:
        raise SystemExit("entry must be exactly one line")
    if ENTRY.endswith("\n"):
        raise SystemExit("entry must not have a trailing newline")
    if not all(ord(ch) < 128 for ch in ENTRY):
        raise SystemExit("entry must be all ASCII")
    if data.decode("utf-8") != ENTRY:
        raise SystemExit("entry failed UTF-8 round-trip")


def main() -> None:
    check_entry()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = ENTRY.encode("utf-8")
    OUTPUT_FILE.write_bytes(data)
    OUTPUT_FILE.chmod(0o644)
    print(f"characters: {len(ENTRY)}")
    print(f"sha256: {sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
