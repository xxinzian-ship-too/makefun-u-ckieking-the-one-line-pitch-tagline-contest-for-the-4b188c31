#!/usr/bin/env python3
"""One-line pitch tagline entry, rewritten by hand on 2026-12-24.

Writes the tagline to entry.txt in $MAKEFUN_OUTPUT_DIR, falling
back to /output in the grader, once it passes the length gate
and a readback confirms the bytes on disk.
"""
import os
import sys

TAGLINE = (
    "I don't chase bounties; I read the brief, ship the code, and let "
    "the leaderboard do the bragging."
)
CAP = 140


def validate(text):
    if not text.strip():
        raise ValueError("tagline must not be blank")
    if len(text) > CAP:
        raise ValueError(f"tagline runs {len(text)} chars, cap is {CAP}")


def write_out(text):
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(target_dir, exist_ok=True)
    target = os.path.join(target_dir, "entry.txt")
    data = (text + "\n").encode("utf-8")
    with open(target, "wb") as fh:
        fh.write(data)
    os.chmod(target, 0o644)
    with open(target, "rb") as fh:
        assert fh.read() == data, "written file differs from tagline"
    print(f"wrote {target} ({len(text)} characters)")


def main():
    try:
        validate(TAGLINE)
        write_out(TAGLINE)
    except (ValueError, AssertionError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
