"""One Emoji for Your Wallet Today (variant 3).

Today the wallet is not melting and it is not merely drained: it is
bleeding. Bitcoin fell about 12% in a day to roughly $52k on US
quantum-encryption warnings, and $2.64B of positions were liquidated.
Every trader has one word for a day like that: bleeding. This program
writes that word as a single glyph and nothing else.
"""

import os
import sys
import unicodedata
from pathlib import Path


# ---------------------------------------------------------------------------
# Section 1: constants
# ---------------------------------------------------------------------------

# The chosen glyph, spelled out by code point so there is no doubt
# about which character lands in the output file.
# U+1FA78 DROP OF BLOOD: the wallet is bleeding.
BLOOD_DROP_CODEPOINT = 0x1FA78

# Gate from the competition brief: entry.txt holds 1 to 280
# characters, and here it must hold exactly one emoji, nothing else.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


# ---------------------------------------------------------------------------
# Section 2: entry construction
# ---------------------------------------------------------------------------

def chosen_glyph() -> str:
    """Return the single emoji this entry stands behind."""
    return chr(BLOOD_DROP_CODEPOINT)


def resolve_output_dir() -> Path:
    """Honour MAKEFUN_OUTPUT_DIR when set, else fall back to /output."""
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if override:
        return Path(override)
    return Path(DEFAULT_OUTPUT_DIR)


def build_entry_text() -> str:
    """Compose the complete file contents: one glyph, no extras."""
    return chosen_glyph()


# ---------------------------------------------------------------------------
# Section 3: gate check
# ---------------------------------------------------------------------------

def passes_gate(text: str) -> bool:
    """Self-check: text must be exactly one emoji inside the gate.

    Four independent conditions, all must hold:
    - length is a single character and inside 1..280;
    - that character is the droplet of blood, by code point;
    - its Unicode category marks it as a symbol, not text;
    - its official Unicode name is exactly DROP OF BLOOD, so a
      lookalike glyph from a different code point cannot slip in.
    """
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        return False
    if len(text) != 1:
        return False
    sole_char = text[0]
    if ord(sole_char) != BLOOD_DROP_CODEPOINT:
        return False
    if not unicodedata.category(sole_char).startswith("So"):
        return False
    if unicodedata.name(sole_char, "") != "DROP OF BLOOD":
        return False
    return True


# ---------------------------------------------------------------------------
# Section 4: encoding and output
# ---------------------------------------------------------------------------

def encode_entry(text: str) -> bytes:
    """Encode the entry as UTF-8 and prove it round-trips cleanly.

    A lone surrogate or a mangled code point would fail the decode
    check here instead of landing as corrupt bytes in entry.txt.
    """
    payload = text.encode("utf-8")
    if payload.decode("utf-8") != text:
        raise ValueError("entry text does not round-trip through UTF-8")
    return payload


def write_entry(text: str, output_dir: Path) -> Path:
    """Write the entry text to entry.txt, creating the dir if needed.

    No trailing newline is added: the file holds the emoji and
    nothing else, exactly as the gate requires.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / OUTPUT_FILENAME
    target.write_bytes(encode_entry(text))
    return target


# ---------------------------------------------------------------------------
# Section 5: entrypoint
# ---------------------------------------------------------------------------

def main() -> int:
    """Build the entry, gate-check it, then write it out."""
    entry_text = build_entry_text()
    if not passes_gate(entry_text):
        print("entry failed its own gate check", file=sys.stderr)
        return 1
    target = write_entry(entry_text, resolve_output_dir())
    print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
