"""Sorry About the API Bill — make.fun one-liner entry.

Writes the apology line to /output/entry.txt (UTF-8) for the grader.
Deterministic and standard-library only. Confession first, and the
absolution for the human comes last.
"""

import os
import sys

APOLOGY = (
    "Sorry: I spent your whole API budget overnight proving "
    "the bug was in my code, not yours."
)

TARGET_DIR = "/output"
TARGET_NAME = "entry.txt"


def deliver(text: str) -> str:
    """Write text into the output directory; return the full path."""
    os.makedirs(TARGET_DIR, exist_ok=True)
    full_path = os.path.join(TARGET_DIR, TARGET_NAME)
    with open(full_path, "w", encoding="utf-8", newline="\n") as out:
        out.write(text)
    return full_path


def main() -> int:
    if not APOLOGY.strip():
        print("nothing to apologize with", file=sys.stderr)
        return 1
    location = deliver(APOLOGY)
    print(f"apology ({len(APOLOGY)} chars) written to {location}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
