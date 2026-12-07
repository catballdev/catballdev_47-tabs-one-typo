"""Entry runner for the '47 Tabs, One Typo' make.fun competition.

Reads the bundled entry line and writes a deterministic, world-readable
copy to entry.txt inside the configured output directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the target output directory, defaulting to /output."""
    # Treat an unset or empty MAKEFUN_OUTPUT_DIR as unset so default /output applies.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy the competition entry line deterministically to the output directory."""
    # Anchor to __file__ rather than cwd because the grader invokes from outside the repo.
    entry_source = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    # Transfer raw bytes to preserve exact UTF-8 output without platform newline translation,
    # then set 0644 so any user or grading process can read the generated artifact.
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_source.read_bytes())
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
