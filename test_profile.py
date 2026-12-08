"""Automated checks for the customer profile editing feature."""
import os
import tempfile
import unittest

fd, db_path = tempfile.mkstemp(suffix=".db")
os.close(fd)
os.environ["DRONEDASH_DB"] = db_path

import app as desk


class ProfileTests(unittest.TestCase):
    def setUp(self):
        with desk.app.app_context():
            desk.get_db().execute("delete from orders")
            desk.get_db().execute("delete from users where role = 'customer'")
        self.client = desk.app.test_client()
        self.client.post("/register", data={"name": "John Smith", "email": "johnsmith@test.com", "phone": "3305550145", "password": "Test1234!"})

    def test_customer_can_update_profile(self):
        result = self.client.post("/profile", data={"name": "John S.", "email": "john.new@test.com", "phone": "3305550199"}, follow_redirects=True)
        self.assertIn(b"updated successfully", result.data)
        self.assertIn(b"John S.", result.data)
        with desk.app.app_context():
            customer = desk.get_db().execute("select name, email, phone from users where role = 'customer'").fetchone()
            self.assertEqual(tuple(customer), ("John S.", "john.new@test.com", "3305550199"))

    def test_missing_field_rejected(self):
        result = self.client.post("/profile", data={"name": "", "email": "johnsmith@test.com", "phone": "3305550145"})
        self.assertIn(b"Fill out every field", result.data)

    def test_email_conflict_rejected(self):
        result = self.client.post("/profile", data={"name": "John Smith", "email": "operator@kent.edu", "phone": "3305550145"})
        self.assertIn(b"already registered", result.data)

    def test_profile_requires_customer_login(self):
        self.client.get("/logout")
        result = self.client.get("/profile")
        self.assertEqual(result.status_code, 302)
        self.assertIn("/login", result.location)


if __name__ == "__main__":
    unittest.main()
