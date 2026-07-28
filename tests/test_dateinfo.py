import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date
from io import StringIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))

from dateinfo.cli import main
from dateinfo.core import build_info, collect, format_row, iter_dates, parse_iso_date


class ParseDateTests(unittest.TestCase):
    def test_parses_iso_date(self):
        self.assertEqual(parse_iso_date('2024-02-29'), date(2024, 2, 29))

    def test_rejects_bad_date(self):
        with self.assertRaises(ValueError):
            parse_iso_date('2024-02-30')


class DateInfoTests(unittest.TestCase):
    def test_leap_day_details(self):
        info = build_info(date(2024, 2, 29))
        self.assertEqual(info.weekday, 'Thursday')
        self.assertEqual(info.iso_label, '2024-W09')
        self.assertEqual(info.day_of_year, 60)

    def test_iso_week_crosses_year_boundary(self):
        info = build_info(date(2021, 1, 1))
        self.assertEqual(info.iso_year, 2020)
        self.assertEqual(info.iso_week, 53)

    def test_format_row_has_expected_fields(self):
        row = format_row(build_info(date(2024, 1, 2)))
        self.assertIn('2024-01-02', row)
        self.assertIn('Tuesday', row)
        self.assertIn('2024-W01', row)


class RangeTests(unittest.TestCase):
    def test_collect_returns_requested_number(self):
        rows = collect(date(2024, 1, 1), 3)
        values = [row.value.isoformat() for row in rows]
        self.assertEqual(values, ['2024-01-01', '2024-01-02', '2024-01-03'])

    def test_range_rejects_zero(self):
        with self.assertRaises(ValueError):
            list(iter_dates(date(2024, 1, 1), 0))

    def test_range_rejects_large_span(self):
        with self.assertRaises(ValueError):
            list(iter_dates(date(2024, 1, 1), 367))


class CliTests(unittest.TestCase):
    def test_default_prints_one_row(self):
        out = StringIO()
        with redirect_stdout(out):
            code = main(['2024-02-29'])
        self.assertEqual(code, 0)
        self.assertEqual(len(out.getvalue().strip().splitlines()), 1)

    def test_range_prints_requested_rows(self):
        out = StringIO()
        with redirect_stdout(out):
            code = main(['2024-02-29', '--range', '3'])
        self.assertEqual(code, 0)
        self.assertEqual(len(out.getvalue().strip().splitlines()), 3)

    def test_json_output_contains_iso_week(self):
        out = StringIO()
        with redirect_stdout(out):
            code = main(['2024-02-29', '--json'])
        self.assertEqual(code, 0)
        self.assertIn('iso_week', out.getvalue())
        self.assertIn('Thursday', out.getvalue())

    def test_invalid_date_returns_two(self):
        out = StringIO()
        err = StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(['not-a-date'])
        self.assertEqual(code, 2)
        self.assertIn('invalid date', err.getvalue())

    def test_range_guard_returns_two(self):
        out = StringIO()
        err = StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            code = main(['2024-01-01', '--range', '0'])
        self.assertEqual(code, 2)
        self.assertIn('range', err.getvalue())


if __name__ == '__main__':
    unittest.main()
