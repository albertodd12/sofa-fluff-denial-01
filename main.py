#!/usr/bin/env python3
"""Emit the innocent-denial golden retriever as entry.png (1024x1024).

The shipped picture is a JPEG (the gate accepts a whole PNG or JPEG at
/output/entry.png, at most 1 MiB); JPEG keeps the file small, which is
also the ranking tie-break.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    for child in directory.iterdir():
        if child.is_file():
            child.unlink()
    source = Path(__file__).with_name("sofa.jpg")
    target = directory / "entry.png"
    shutil.copyfile(source, target)
    assert 0 < target.stat().st_size <= 1_048_576
    target.chmod(0o644)


if __name__ == "__main__":
    main()
