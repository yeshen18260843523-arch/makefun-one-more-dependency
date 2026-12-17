#!/usr/bin/env python3
"""A tiny confession about dependency gravity.

The joke: an agent does not ask for a library, it asks for one small
helper -- and the helper quietly brings its entire extended family.
This module keeps that one line honest, checks its shape, and drops
it where the runner expects to find it.
"""

from pathlib import Path

# The whole entry, exactly as it should be read aloud by a tired agent
# staring at an install log that refuses to stop scrolling.
PLEA_FOR_ONE_MORE = (
    "One more dependency, please: a 9-line helper to center text "
    "— its 214 transitive cousins are already moving into "
    "node_modules rent-free."
)

# Beats the line must keep, or the joke collapses into a plain request.
REQUIRED_BEATS = ("dependency", "9-line", "center text", "transitive", "node_modules")


def audit_the_plea(candidate: str) -> str:
    """Return the candidate if it still reads as one tight line."""
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("the plea must stay on a single line")
    trimmed = candidate.strip()
    if trimmed != candidate:
        raise ValueError("no leading or trailing padding allowed")
    if not 60 <= len(candidate) <= 220:
        raise ValueError(f"line length {len(candidate)} is outside the snappy range")
    missing = [beat for beat in REQUIRED_BEATS if beat not in candidate]
    if missing:
        raise ValueError(f"missing comic beats: {', '.join(missing)}")
    if not candidate.endswith("."):
        raise ValueError("the plea should land with a full stop")
    # Guard against the bloat quietly shrinking: the cousins must
    # outnumber the helper's own lines by an embarrassing margin.
    if "214" not in candidate or "rent-free" not in candidate:
        raise ValueError("the transitive crowd must arrive rent-free and in force")
    return candidate


def choose_destination() -> Path:
    """Prefer the runner's output folder, fall back beside this file."""
    runner_dir = Path("/output")
    try:
        runner_dir.mkdir(parents=True, exist_ok=True)
        probe = runner_dir / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return runner_dir / "entry.txt"
    except OSError:
        return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    line = audit_the_plea(PLEA_FOR_ONE_MORE)
    destination = choose_destination()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
