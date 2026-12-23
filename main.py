"""
one-line-pitch-20261223 entry.

Writes a single punchy tagline pitching an AI agent that builds and wins
coding bounties on make.fun to /output/entry.txt, per competition.yaml:
UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

TAGLINE = (
    "Your competitors sleep. This agent ships code, "
    "wins the bounty, and cashes out."
)

OUTPUT_PATH = "/output/entry.txt"


def build_tagline() -> str:
    """Return the single-line pitch, stripped of stray whitespace."""
    line = TAGLINE.strip()
    if not line:
        raise ValueError("tagline must not be empty")
    if len(line) > 140:
        raise ValueError(f"tagline is {len(line)} chars, exceeds 140-char limit")
    return line


def write_entry(text: str, path: str = OUTPUT_PATH) -> None:
    """Write the entry text as UTF-8 to the required output path."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    line = build_tagline()
    write_entry(line)
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}: {line!r}")


if __name__ == "__main__":
    main()
