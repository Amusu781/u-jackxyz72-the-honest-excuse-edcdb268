#!/usr/bin/env python3
"""Write one honest excuse for missing a deadline to entry.txt."""

import os
import shutil

LINE = (
    "Sorry it's late: on Tuesday the report was '90% done' — title slide, "
    "three headings, one chart with no data — so Wednesday and Thursday "
    "were spent doing the last 10%, which was the report."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(output_dir, exist_ok=True)

    # Clear only the contents; never delete the output directory itself.
    for name in os.listdir(output_dir):
        path = os.path.join(output_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)

    assert LINE == LINE.strip(), "line must not have surrounding whitespace"
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)

    # Verify what landed on disk is exactly the one line intended.
    with open(entry_path, encoding="utf-8") as f:
        assert f.read() == LINE, "written entry.txt does not match LINE"


if __name__ == "__main__":
    main()
