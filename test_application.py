import unittest
from datetime import date, timedelta

from application import Application


class TestApplication(unittest.TestCase):
    def test_default_status_is_applied(self):
        app = Application("Safaricom", "Software Intern", "2026-12-10")
        self.assertEqual(app.status, "Applied")

    def test_days_since_applied_today_is_zero(self):
        app = Application("Safaricom", "Software Intern", str(date.today()))
        self.assertEqual(app.days_since_applied(), 0)

    def test_days_since_applied_ten_days_ago(self):
        ten_days_ago = date.today() - timedelta(days=10)
        app = Application("Safaricom", "Software Intern", str(ten_days_ago))
        self.assertEqual(app.days_since_applied(), 10)


if __name__ == "__main__":
    unittest.main()