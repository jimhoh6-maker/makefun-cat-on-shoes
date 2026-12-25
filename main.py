"""Cat shoe hostage — write the one-line entry to ``entry.txt``.

The cat has claimed the warm shoes and the moral high ground; all this
script has to do is deliver the excuse intact. :func:`_validate` confirms
:data:`LINE` is a single line of at most 159 characters before writing,
and :func:`main` reports any violation on stderr with exit code ``1``.

The entry is written to ``/output/entry.txt`` for the bounty runner, or
to ``./output/entry.txt`` when ``/output`` cannot be used locally.
"""

import sys
from pathlib import Path

LINE = "My cat sat on my warm shoes, stared me down, and made it clear leaving would be an act of war."
MAX_CHARS = 159
ENTRY_FILENAME = "entry.txt"
PRIMARY_OUTPUT_DIR = Path("/output")


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(PRIMARY_OUTPUT_DIR)
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
