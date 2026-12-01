"""Create a new day folder from the template.
Usage: python create_day.py 1
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def main():
    if len(sys.argv) != 2:
        print("Usage: python create_day.py <day_number>")
        return
    day = int(sys.argv[1])
    folder = ROOT / f"day{day:02d}"
    folder.mkdir(exist_ok=True)
    shutil.copy(ROOT / "template" / "solution.py", folder / "solution.py")
    (folder / "example.txt").touch(exist_ok=True)
    (folder / "input.txt").touch(exist_ok=True)
    (folder / "notes.md").write_text(
        f"# Day {day} - Notes\n\n"
        "## What I tried\n\n\n"
        "## What blocked me\n\n\n"
        "## What I learned\n\n\n"
        "## AI help used (if any)\n\n",
        encoding="utf-8",
    )
    print(f"Created {folder}")


if __name__ == "__main__":
    main()
