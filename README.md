# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com/) puzzles. 2026 solutions are written in Python to prep for my internship.

## Layout

```
YEAR/DAY/DAY.py    # solution for one day, e.g. 2026/1/1.py
template.py        # starting point copied into each new day
new.py             # sets up a new day
```

## Usage

Set up a new day (requires [aoc-cli](https://github.com/scarvalhojr/aoc-cli) and a session cookie):

```
python new.py              # today's puzzle
python new.py 2026 1       # a specific day
```

This creates the day's folder, copies in the template, and downloads the puzzle input and description. Safe to re-run (e.g. after part 1 to fetch part 2). An existing solution file is never overwritten.

Run a solution from its folder:

```
python 1.py                # real input
python 1.py ex             # example from the puzzle
```

## Inputs

Real inputs and descriptions are not included. Advent of Code asks people not to share them. To run these solutions, use your own input from the site.
