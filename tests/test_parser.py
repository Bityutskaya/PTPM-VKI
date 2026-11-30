import unittest
import os, sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.parser import ForumParser
from src.database import DatabaseRepository

FIXTURE = os.path.join(os.path.dirname(__file__), "fixtures", "sample_page.html")


class TestForumParser(unittest.TestCase):
    def setUp(self):
        self.parser = ForumParser()
        with open(FIXTURE, encoding="utf-8") as f:
            self.html = f.read()

    def test_parse_html_extracts_all_posts(self):
        posts = self.parser.parse_html(self.html)
        self.assertEqual(len(posts), 3)
        ids = [p["id"] for p in posts]
        self.assertEqual(ids, [1, 2, 3])

    def test_parse_html_extracts_fields(self):
        posts = self.parser.parse_html(self.html)
        first = posts[0]
        self.assertEqual(first["name"], "alice")
        self.assertIn("Привет", first["message"])
        self.assertIn("<b>мир</b>", first["message"])  # сохраняется HTML-разметка

    def test_save_to_db(self):
        posts = self.parser.parse_html(self.html)
        repo = DatabaseRepository(":memory:")
        try:
            self.assertEqual(self.parser.save_to_db(posts, repo), 3)
            self.assertEqual(repo.get_by_id(1)["name"], "alice")
        finally:
            repo.close()


if __name__ == "__main__":
    unittest.main()