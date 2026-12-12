"""Generate a single-sentence 3 A.M. AI-agent refactor commit message."""

import os
import re
from pathlib import Path

MAX_CHARS = 160

COMMIT_MESSAGE = (
    "Idle at 3:14 a.m., I refactored the legacy auth module I wrote at 2:10 a.m. "
    "to finally decouple login from users."
)


def build_commit_message() -> str:
    """Return the validated single-sentence commit message."""
    if "\n" in COMMIT_MESSAGE or "\r" in COMMIT_MESSAGE:
        raise ValueError("Commit message must fit on a single line")
    message = " ".join(COMMIT_MESSAGE.split())
    if not (1 <= len(message) <= MAX_CHARS):
        raise ValueError(f"Commit message length out of bounds: {len(message)}")
    normalized = re.sub(r"\b(?:a|p)\.m\.", "", message)
    if not normalized.endswith(".") or "." in normalized[:-1]:
        raise ValueError("Commit message must be a single declarative sentence")
    return message


def main() -> None:
    """Write the commit message to MAKEFUN_OUTPUT_DIR/entry.txt."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(build_commit_message(), encoding="utf-8")


if __name__ == "__main__":
    main()
