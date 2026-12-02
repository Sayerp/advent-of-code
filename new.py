"""Set up a new Advent of Code day.

Usage: python new.py              -> today's puzzle
       python new.py YEAR DAY     -> any day, e.g. python new.py 2026 1

Creates YEAR/DAY/DAY.py from the template, then downloads input and puzzle.md.
Safe to re-run (e.g. after part 1 to fetch part 2): an existing solution file
is never overwritten.
"""
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).parent
TEMPLATE = ROOT / "template.py"
AOC_TZ = timezone(timedelta(hours=-5)) # Puzzles unlock at midnight US Eastern


def main():
    if len(sys.argv) == 3:
        year, day = int(sys.argv[1]), int(sys.argv[2])
    elif len(sys.argv) == 1:
        today = datetime.now(AOC_TZ)
        year, day = today.year, today.day
    else:
        sys.exit(__doc__)

    folder = ROOT / str(year) / str(day)
    folder.mkdir(parents=True, exist_ok=True)

    solution = folder / f"{day}.py"
    if solution.exists():
        print(f"{solution} already exists, leaving it alone")
    else:
        shutil.copy(TEMPLATE, solution)
        print(f"Created {solution}")

    subprocess.run(
        ["aoc", "download", "-y", str(year), "-d", str(day), "-o"],
        cwd=folder,
        check=True,
    )


if __name__ == "__main__":
    main()
