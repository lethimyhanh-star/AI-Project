import unittest
from datetime import date, datetime

from utils.format_date import format_date


class FormatDateTest(unittest.TestCase):
    def test_date_object(self):
        self.assertEqual(format_date(date(2026, 12, 1)), "01/12/2026")

    def test_datetime_ignores_time(self):
        self.assertEqual(format_date(datetime(2026, 3, 5, 23, 59)), "05/03/2026")

    def test_iso_string(self):
        self.assertEqual(format_date("2026-07-15"), "15/07/2026")

    def test_iso_datetime_string_with_whitespace(self):
        self.assertEqual(format_date("  2026-07-15T08:30:00 "), "15/07/2026")

    def test_leap_day(self):
        self.assertEqual(format_date(date(2024, 2, 29)), "29/02/2024")

    def test_year_padded_to_four_digits(self):
        self.assertEqual(format_date(date(999, 1, 1)), "01/01/0999")

    def test_invalid_string_raises_value_error(self):
        with self.assertRaises(ValueError):
            format_date("2026-02-30")

    def test_unsupported_type_raises_type_error(self):
        with self.assertRaises(TypeError):
            format_date(20261201)


if __name__ == "__main__":
    unittest.main()
