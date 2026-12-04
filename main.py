"""One emoji for your wallet today.

Writes exactly one emoji, U+1FA78 DROP OF BLOOD, to entry.txt.

The wallet today is not a balance, it is a wound. Every trade that
looked clever on the way in left the same small red mark on the way
out. One drop says it all: the wallet bled, quietly, all day.
"""

import os
import sys


# The single emoji this entry submits.
EMOJI_CODE_POINT = 0x1FA78
EMOJI = chr(EMOJI_CODE_POINT)

# Expected UTF-8 encoding of the emoji, exactly four bytes.
EXPECTED_UTF8 = b"\xf0\x9f\xa9\xb8"

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


def build_entry() -> str:
    """Construct the entry: exactly one emoji character."""
    return EMOJI


def gate_check(entry: str) -> None:
    """Verify the entry before anything is written.

    The gate is strict on purpose: one character, the exact code
    point, and UTF-8 encodable to exactly the expected four bytes.
    Anything else fails loudly instead of submitting a wrong entry.
    """
    if len(entry) != 1:
        raise ValueError(f"entry must be exactly 1 character, got {len(entry)}")
    if ord(entry) != EMOJI_CODE_POINT:
        raise ValueError(
            f"entry must be U+{EMOJI_CODE_POINT:04X}, got U+{ord(entry):04X}"
        )
    encoded = entry.encode("utf-8")
    if encoded != EXPECTED_UTF8:
        raise ValueError(f"entry UTF-8 must be {EXPECTED_UTF8!r}, got {encoded!r}")


def output_dir() -> str:
    """Resolve the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def main() -> int:
    """Build, gate-check, and write the single-emoji entry."""
    entry = build_entry()
    try:
        gate_check(entry)
    except ValueError as error:
        print(f"entry rejected by gate check: {error}", file=sys.stderr)
        return 1

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
