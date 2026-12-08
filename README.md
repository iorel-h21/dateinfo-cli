# dateinfo-cli

`dateinfo` prints the weekday, ISO week, and day-of-year for every date in a range. It is a small standard-library Python tool for checking sprint boundaries, release windows, or any date sequence from the terminal.

The default output is a fixed-width text row. Add `--json` when another script needs structured data.

## Quick start

Run directly from a checkout:

```sh
PYTHONPATH=src python -m dateinfo 2024-02-29 --range 7
```

Sample output:

```text
2024-02-29  Thursday   ISO 2024-W09  day 060
2024-03-01  Friday     ISO 2024-W09  day 061
2024-03-02  Saturday   ISO 2024-W09  day 062
2024-03-03  Sunday     ISO 2024-W09  day 063
2024-03-04  Monday     ISO 2024-W10  day 064
2024-03-05  Tuesday    ISO 2024-W10  day 065
2024-03-06  Wednesday  ISO 2024-W10  day 066
```

## Options

| Option | Meaning |
| --- | --- |
| `date` | Start date in `YYYY-MM-DD` form. Required. |
| `--range N` | Number of consecutive days to report. Defaults to `1`; maximum `366`. |
| `--json` | Print a JSON array instead of text rows. |
| `-h`, `--help` | Show the built-in argument help. |

Exit codes are `0` for a successful report and `2` for invalid input.

## JSON output

JSON mode prints one object per date. Each object contains `value`, `weekday`, `iso_year`, `iso_week`, `iso_weekday`, and `day_of_year`.

The array is ordered by date, starting with the date passed on the command line.

```sh
PYTHONPATH=src python -m dateinfo 2024-01-01 --range 2 --json
```

Use this form when piping into another script:

```sh
PYTHONPATH=src python -m dateinfo 2024-01-01 --range 2 --json > dates.json
```

## Project layout

```text
src/dateinfo/
  __init__.py   package exports
  __main__.py   python -m entry point
  cli.py        argument parsing and output
  core.py       date parsing, range checks, formatting
tests/
  test_dateinfo.py
pyproject.toml
README.md
LICENSE
```

## Development

Run the test suite with the standard library runner:

```sh
python -m unittest discover -s tests
```

Check that the package compiles:

```sh
python -m py_compile src/dateinfo/*.py tests/test_dateinfo.py
```

## Notes

The tool follows the proleptic Gregorian calendar and ISO-8601 week rules. ISO weeks can belong to the previous or next calendar year, so a date such as `2021-01-01` reports ISO year `2020` and week `53`.

Ranges are inclusive of the start date and capped at 366 days. The command performs no network access and writes no files unless shell redirection is used.

## License

MIT. See `LICENSE`.
