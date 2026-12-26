#!/usr/bin/env python3
"""Present in the Minutes — a blink that outlived the meeting."""

import os
from pathlib import Path

# The minutes record attendance; the eyelids filed a dissent at 2:47.
LINE = "Sorry, I blinked at 2:47 and woke to a sequel, a prequel, and my name in the minutes as 'present.'"


def candidate_paths():
    """Yield output locations in judging order, env override first."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        yield Path(env_dir).expanduser() / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path("output/entry.txt")
    yield Path("./entry.txt")


def main():
    # Print first so the excuse survives even if every disk refuses it,
    # then persist to the first writable candidate and stop.
    print(LINE, flush=True)
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE + "\n", encoding="utf-8")
            return 0
        except Exception:
            continue
    return 0


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
