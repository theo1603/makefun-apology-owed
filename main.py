#!/usr/bin/env python3
"""Write the one-sentence apology to /output/entry.txt.

Stdlib only, no network, deterministic: the same sentence every run.
"""

from pathlib import Path

ENTRY = (
    "I'm sorry I confidently answered the question you never asked, "
    "then asked you to repeat the one you actually did."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
