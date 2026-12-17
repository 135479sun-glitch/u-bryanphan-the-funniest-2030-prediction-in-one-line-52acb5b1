#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line — make.fun entry.

Craft notes
-----------
Two believable 2030 details (live subtitles on a family video
call, a robot making tea) set up the one thing that will not
change: an 87-year-old grandma opening her 6 a.m. call by
deciding you look thin. The numbers (87, 6 a.m.) make it a
specific household, not a generic future, and the sting lands
on the routine, warmly, with nobody mocked.
"""

import os
import stat
from pathlib import Path

LIMIT = 160  # gate: entry.txt is 1 to 160 characters

TEXT = """In 2030, my 87-year-old grandma's 6 a.m. video call will have live subtitles and a robot making tea, and still open with: 'You look thin. Eat.'"""


def validate(text: str) -> str:
    """Return text unchanged, or raise if it breaks the gate rules."""
    if not text.strip():
        raise ValueError("entry text must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry text is {len(text)} chars; limit is {LIMIT}")
    for part in ('2030', 'grandma', 'robot'):
        if part not in text:
            raise ValueError(f"missing required part: {part}")
    return text


def output_dir() -> Path:
    """Where entry.txt goes: MAKEFUN_OUTPUT_DIR if set, else /output.

    Falls back to a local ``output/`` folder next to this file when
    /output is not writable (a plain local run outside the harness).
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    default = Path("/output")
    try:
        default.mkdir(parents=True, exist_ok=True)
        if os.access(default, os.W_OK):
            return default
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    text = validate(TEXT)
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    # Deterministic bytes: UTF-8, no trailing newline, mode 0644.
    target.write_bytes(text.encode("utf-8"))
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(text)
    print(f"\n[{len(text)} characters, limit {LIMIT}]")


if __name__ == "__main__":
    main()
