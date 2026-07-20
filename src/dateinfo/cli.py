'''Command-line interface for dateinfo.'''
from __future__ import annotations

import argparse
import json
import sys

from .core import MAX_RANGE, collect, format_row, parse_iso_date


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='dateinfo',
        description='Report weekday and ISO week details for a date range.',
    )
    parser.add_argument('date', help='start date in YYYY-MM-DD format')
    parser.add_argument(
        '--range',
        dest='days',
        type=int,
        default=1,
        metavar='N',
        help=f'number of days to report, 1 to {MAX_RANGE} (default: 1)',
    )
    parser.add_argument(
        '--json',
        action='store_true',
        help='print machine-readable JSON instead of a text table',
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        start = parse_iso_date(args.date)
        rows = collect(start, args.days)
    except ValueError as exc:
        print(f'dateinfo: {exc}', file=sys.stderr)
        return 2

    if args.json:
        payload = [row.as_dict() for row in rows]
        print(json.dumps(payload, indent=2))
    else:
        for row in rows:
            print(format_row(row))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
