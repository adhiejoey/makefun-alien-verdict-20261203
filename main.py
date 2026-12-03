#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

A tiny delivery script for a make.fun micro bounty: an alien's one-star
review of planet Earth, squeezed into at most two sentences.

The review itself lives in entry.txt next to this script and is never edited
here. This script only reads it, checks it against the bounty rules (valid
UTF-8, 1-250 characters, no more than two sentences, a single line), and
copies it byte-for-byte into the output folder make.fun expects.

Usage:
    python3 main.py
    MAKEFUN_OUTPUT_DIR=/tmp/demo python3 main.py
"""

from __future__ import annotations

import os
import re
import sys

MAX_LENGTH = 250
TERMINATORS = re.compile(r"[.!?]")
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"


class ReviewRejected(Exception):
    """The stored review breaks one of the bounty rules."""


def script_dir() -> str:
    return os.path.dirname(os.path.abspath(__file__))


def output_dir() -> str:
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return wanted if wanted else DEFAULT_OUTPUT_DIR


def read_stored_review() -> bytes:
    source = os.path.join(script_dir(), "entry.txt")
    try:
        with open(source, "rb") as handle:
            return handle.read()
    except OSError as exc:
        raise ReviewRejected(
            f"cannot open entry.txt next to this script: {exc}"
        ) from exc


def validate_review(raw: bytes) -> str:
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        raise ReviewRejected("entry.txt is not valid UTF-8 text")
    if not text.strip():
        raise ReviewRejected("entry.txt is empty or only whitespace")
    if len(text) > MAX_LENGTH:
        raise ReviewRejected(
            f"review is {len(text)} characters; "
            f"the bounty allows at most {MAX_LENGTH}"
        )
    if "\n" in text or "\r" in text:
        raise ReviewRejected(
            "review must sit on one line with no newline inside it"
        )
    endings = len(TERMINATORS.findall(text))
    if endings > 2:
        raise ReviewRejected(
            f"review has {endings} sentence endings; "
            "the bounty allows at most 2"
        )
    return text


def write_review(text: str) -> str:
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, OUTPUT_NAME)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return target


def run() -> int:
    try:
        review = validate_review(read_stored_review())
        target = write_review(review)
    except ReviewRejected as problem:
        print(f"review rejected: {problem}", file=sys.stderr)
        return 1
    print(f"delivered {len(review)}-character review to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
