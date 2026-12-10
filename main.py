#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 home-recipe entry for the make.fun bounty
"Baccarat Rouge 540: Write the Home Recipe" ($2 USDC) to /output/entry.txt.

The entry must be non-empty UTF-8 text of 1 to 1000 characters. The program
validates the text before writing anything and exits non-zero on failure,
so a bad entry can never produce a stale or invalid output file.
"""

import os
import sys

# Bounty limits for a text entry.
MIN_LENGTH = 1
MAX_LENGTH = 1000

ENTRY = (
    "Baccarat Rouge 540–inspired home recipe: 9 ml 96% perfumer's alcohol, "
    "10 drops ambroxan 10% (amberwood), 6 drops saffron tincture 5%, "
    "4 drops jasmine absolute 10%, 4 drops Atlas cedar 10%, "
    "3 drops fir balsam 10%, 2 drops ethyl maltol 1%; mix in glass, cap, "
    "macerate 10–14 days in a cool dark drawer, then filter through coffee "
    "paper; crucial step: dose the saffron in two stages—half before "
    "maceration, half after—so it stays leathery, not medicinal; safety: "
    "external use only, patch-test, avoid eyes and children, ventilate "
    "while blending."
)

OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str:
    """Check the entry is non-empty UTF-8 text within the length limits.

    Also rejects embedded newlines and control characters (other than the
    trailing newline added at write time), so the output file is always
    exactly one line. Returns the entry unchanged on success, raises
    ValueError otherwise.
    """
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    text.encode("utf-8")  # raises UnicodeEncodeError on non-encodable text
    if "\n" in text or "\r" in text:
        raise ValueError("entry must not contain line breaks")
    if any(ord(ch) < 0x20 and ch not in ("\t",) for ch in text):
        raise ValueError("entry must not contain control characters")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"must be {MIN_LENGTH}-{MAX_LENGTH}"
        )
    return text


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated entry plus a trailing newline, creating the dir."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def main() -> int:
    try:
        validate_entry(ENTRY)
    except (ValueError, UnicodeEncodeError) as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    write_entry(ENTRY)
    print(f"wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
