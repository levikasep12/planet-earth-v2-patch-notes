#!/usr/bin/env python3
"""Entry program for Planet Earth v2.0 Patch Notes.

One changelog line for the planet's big update: seasons fixed,
humans still ignoring the release notes. The script enforces
the changelog voice (a version tag, one line, at most 200
characters) and writes entry.txt to the output directory.
Deterministic, offline, and indifferent to the launch
directory.
"""

import os
from pathlib import Path

PATCH_NOTE = (
    "v2.0: Fixed seasons loading in the wrong hemisphere; known issue "
    "— humans keep clicking 'remind me later' on the climate update."
)

MAX_CHARS = 200


def output_dir() -> Path:
    """Grader output directory, honouring MAKEFUN_OUTPUT_DIR."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_gate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned.startswith("v2.0:"):
        raise ValueError("a patch note opens with its version tag")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the patch note spills onto a second line")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(f"the patch note runs to {len(cleaned)} characters")
    if "known issue" not in cleaned:
        raise ValueError("every honest changelog ships a known issue")
    return cleaned


def main() -> None:
    destination = output_dir() / "entry.txt"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes((check_gate(PATCH_NOTE) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
