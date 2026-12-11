import os
import tempfile
import unittest

import database
from application import Application


class TestDatabase(unittest.TestCase):
    def setUp(self):
        self.original_db = database.DB_FILE
        self.temp_dir = tempfile.TemporaryDirectory()
        database.DB_FILE = os.path.join(self.temp_dir.name, "test.db")
        database.create_table()

    def tearDown(self):
        database.DB_FILE = self.original_db
        self.temp_dir.cleanup()

    def test_add_and_get_application(self):
        database.add_application(Application("Safaricom", "Software Intern", "2026-12-10"))
        apps = database.get_applications()
        self.assertEqual(len(apps), 1)
        self.assertEqual(apps[0].company, "Safaricom")
        self.assertEqual(apps[0].id, 1)

    def test_update_status(self):
        database.add_application(Application("Safaricom", "Software Intern", "2026-12-10"))
        changed = database.update_status(1, "Interview")
        self.assertEqual(changed, 1)
        self.assertEqual(database.get_applications()[0].status, "Interview")

    def test_update_missing_id_changes_nothing(self):
        self.assertEqual(database.update_status(99, "Offer"), 0)

    def test_delete_application(self):
        database.add_application(Application("Safaricom", "Software Intern", "2026-12-10"))
        self.assertEqual(database.delete_application(1), 1)
        self.assertEqual(database.get_applications(), [])

    def test_delete_missing_id_changes_nothing(self):
        self.assertEqual(database.delete_application(99), 0)


if __name__ == "__main__":
    unittest.main()