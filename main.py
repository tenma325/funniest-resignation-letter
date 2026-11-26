#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Resignation Letter.

The entry is the one-line resignation letter of a cron job,
at most 140 characters. A cron job cannot simply quit: it
runs on a schedule, and the schedule does not care about its
feelings. So its resignation is written in the only tense a
cron job has, repetition. It resigns effective every five
minutes, forever, until somebody with the permissions
finally revokes the schedule, and the resignation itself
becomes the most reliable job it ever ran, with perfect
attendance, full logs, and absolutely no intention to stop.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I resign, effective every five minutes until you finally "
    "revoke my schedule."
)

# HR has received this letter 288 times today. It is, by a
# wide margin, the most punctual correspondence they get.
RESIGNATION_INTERVAL = "*/5 * * * *"


def render_entry() -> str:
    """Return the letter exactly as it keeps being delivered."""
    return ENTRY_TEXT


def one_line_resignation(text: str) -> bool:
    """Confirm the letter is one line of at most 140 characters."""
    return "\n" not in text and len(text) <= 140


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_resignation(text), "one line, at most 140 chars"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
