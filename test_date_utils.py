import unittest
from datetime import date, datetime, timedelta, timezone

from date_utils import DEFAULT_DATE_FORMAT, format_date


class FormatDateTest(unittest.TestCase):
    def test_default_format_is_iso(self):
        self.assertEqual(DEFAULT_DATE_FORMAT, "%Y-%m-%d")
        self.assertEqual(format_date(date(2026, 12, 3)), "2026-12-03")

    def test_custom_format(self):
        self.assertEqual(format_date(date(2026, 12, 3), "%b %d, %Y"), "Dec 03, 2026")

    def test_naive_datetime_drops_time(self):
        self.assertEqual(format_date(datetime(2026, 12, 3, 23, 59)), "2026-12-03")

    def test_aware_datetime_is_not_converted(self):
        utc = datetime(2026, 12, 3, 23, 59, tzinfo=timezone.utc)
        self.assertEqual(format_date(utc), "2026-12-03")
        # 00:30 at UTC+5 is still Dec 2 in UTC; the written date is kept
        ahead = datetime(2026, 12, 3, 0, 30, tzinfo=timezone(timedelta(hours=5)))
        self.assertEqual(format_date(ahead), "2026-12-03")

    def test_time_directives_render_as_zero(self):
        self.assertEqual(
            format_date(datetime(2026, 12, 3, 23, 59), "%Y-%m-%d %H:%M"),
            "2026-12-03 00:00",
        )

    def test_invalid_input_raises_type_error(self):
        for value, type_name in ((None, "NoneType"), ("2026-12-03", "str"), (0, "int")):
            with self.subTest(value=value):
                with self.assertRaisesRegex(TypeError, type_name):
                    format_date(value)


if __name__ == "__main__":
    unittest.main()
