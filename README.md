# Advent of Code Solutions

Solutions for [Advent of Code](https://adventofcode.com) using
[advent-of-code-py](https://pypi.org/project/advent-of-code-py/).

## Setup

```bash
uv sync
uv run aocpy config add <session-name> <session-value>
```

## Run

```bash
uv run aoc list                          # list solutions with solved status (✓)
uv run aoc groups                        # list year and day groups
uv run aoc run 2026-1-1                  # run 2026 day 1 part 1
uv run aoc run 2026-1                    # run both parts of 2026 day 1
uv run aoc run 2026                      # run every solution of 2026
uv run aoc run 2026-1-1 -i example.txt   # run with example input, never submitted
uv run aoc run 2026 --no-submit -t       # run without submitting and print time taken
uv run aoc all                           # run all solutions
```

Add `--json` to `run`, `all`, `list` or `groups` for JSON output.

## Layout

```
advent_of_code_solutions/
    cli.py           # registers every solve/submit function of the package automatically
    year_YYYY/
        __init__.py  # empty
        dayNN.py     # part_1 / part_2 returning int
```

To add a day, create `year_YYYY/dayNN.py` with functions decorated with `solve(YYYY, N, part)` or
`submit(YYYY, N, part)`. It is picked up automatically as `YYYY-N-part`. To add a year, create a `year_YYYY` package
with an empty `__init__.py`. Use `solve` to only print an answer and `submit` to send it to the server.

## License

Code in this repository is licensed under the [MIT License](LICENSE). Advent of Code puzzle text and inputs belong to
Advent of Code and are not included in this repository.
