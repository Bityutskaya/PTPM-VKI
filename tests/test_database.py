import unittest
import sqlite3
import sys, os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.database import DatabaseRepository


class TestDatabaseRepository(unittest.TestCase):
    def setUp(self):
        self.repo = DatabaseRepository(":memory:")

    def tearDown(self):
        self.repo.close()

    # ---- add ----
    def test_add_success(self):
        self.assertTrue(self.repo.add(1, "alice", "hello"))
        self.assertIsNotNone(self.repo.get_by_id(1))

    def test_add_duplicate_raises(self):
        self.repo.add(1, "alice", "hello")
        with self.assertRaises(sqlite3.IntegrityError):
            self.repo.add(1, "bob", "dup")

    def test_add_invalid_type_raises(self):
        with self.assertRaises(TypeError):
            self.repo.add("1", "alice", "hello")

    def test_add_too_long_message_raises(self):
        with self.assertRaises(ValueError):
            self.repo.add(1, "alice", "x" * 9000)

    # ---- get_by_id ----
    def test_get_by_id_existing(self):
        self.repo.add(5, "alice", "hi")
        row = self.repo.get_by_id(5)
        self.assertEqual(row["name"], "alice")
        self.assertEqual(row["message"], "hi")

    def test_get_by_id_missing(self):
        self.assertIsNone(self.repo.get_by_id(999))

    # ---- get_by_name ----
    def test_get_by_name_returns_all(self):
        self.repo.add(1, "alice", "a")
        self.repo.add(2, "alice", "b")
        self.repo.add(3, "bob", "c")
        rows = self.repo.get_by_name("alice")
        self.assertEqual(len(rows), 2)

    def test_get_by_name_empty(self):
        self.assertEqual(self.repo.get_by_name("nobody"), [])

    # ---- update ----
    def test_update_success(self):
        self.repo.add(1, "alice", "old")
        self.assertTrue(self.repo.update(1, "new"))
        self.assertEqual(self.repo.get_by_id(1)["message"], "new")

    def test_update_missing_raises(self):
        with self.assertRaises(LookupError):
            self.repo.update(42, "new")

    def test_update_too_long_raises(self):
        self.repo.add(1, "alice", "old")
        with self.assertRaises(ValueError):
            self.repo.update(1, "x" * 9000)

    # ---- delete ----
    def test_delete_success(self):
        self.repo.add(1, "alice", "hi")
        self.assertTrue(self.repo.delete(1))
        self.assertIsNone(self.repo.get_by_id(1))

    def test_delete_missing_returns_false(self):
        self.assertFalse(self.repo.delete(12345))


if __name__ == "__main__":
    unittest.main()