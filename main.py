"""Write the single instant-noodle upgrade sentence for the make.fun grader."""

import os
from pathlib import Path


def main() -> None:
    entry_path = Path(__file__).resolve().with_name("noodle.txt")
    lines = entry_path.read_text(encoding="utf-8").splitlines()
    if len(lines) != 1 or not lines[0].strip():
        raise ValueError("noodle.txt must contain exactly one non-empty line")

    entry = lines[0]
    if len(entry) < 1 or len(entry) > 180:
        raise ValueError("entry must contain between 1 and 180 characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
