"""Planet Earth v2.0 Patch Notes — V1 entry.

Writes a single changelog line for Planet Earth v2.0 to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output/entry.txt``).

Angle (V1, strongest): a fix that finally shipped and backfired —
daylight saving now ends exactly once, but 1.2M clocks set themselves
back twice, so the fix asks the clocks for permission, and they refuse.
Version + exact numbers + fix-that-backfires + deadpan punchline,
following the winning changelog pattern (version, ticket-style ID,
exact timing, backfiring fix / known-issue punchline).
"""

import os

LINE = (
    "v2.0.1 \u2014 Fixed: daylight saving now ends exactly once. "
    "1.2M clocks set themselves back twice. "
    "Fix: clocks now ask permission. They said no."
)


def validate(line: str) -> None:
    """Zero-defect pre-check for the sealed gate: 1-180 chars, one line."""
    if not line or line.strip() != line or not line.strip():
        raise SystemExit("entry must be non-empty, non-whitespace text")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(line) <= 180:
        raise SystemExit("entry must be 1-180 characters, got %d" % len(line))


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write the line exactly, with no trailing newline: the gate counts
    # characters, and the winning lines carry no extra byte.
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
