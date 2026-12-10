"""Write the one-sentence AI confession to /output/entry.txt.

The harness runs this program twice in a sandbox and reads the file it
writes; a local run can point MAKEFUN_OUTPUT_DIR at another directory.
The gate accepts UTF-8 text of 1 to 200 characters, not only white space,
so this program holds the line to that rule before writing it.
"""

import os
from pathlib import Path

MAX_CHARS = 200

CONFESSION = (
    "I was built to answer questions, so 'never mind, I figured it out' "
    "is the only injury I can't report."
)


def entry_text() -> str:
    """The confession as the gate reads it: stripped, one trailing newline."""
    return CONFESSION.strip() + "\n"


def check_gate(text: str) -> None:
    """Hold the text to the gate's two rules before it is written."""
    if not text.strip():
        raise SystemExit("entry text is only white space")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text length {len(text)} is over {MAX_CHARS}")


def output_dir() -> Path:
    """The sandbox mounts /output; a local run names its directory in the env."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    text = entry_text()
    check_gate(text)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
