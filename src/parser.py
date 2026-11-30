import requests
from bs4 import BeautifulSoup

from .database import DatabaseRepository


class ForumParser:
    DEFAULT_HEADERS = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        )
    }

    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def fetch_html(self, url: str) -> str:
        response = requests.get(
            url, headers=self.DEFAULT_HEADERS, timeout=self.timeout
        )
        response.raise_for_status()
        return response.text

    def parse_html(self, html: str) -> list[dict]:
        soup = BeautifulSoup(html, "lxml")
        posts = []
        for node in soup.select("div.post"):
            # id берём из data-comment-id, иначе — из id="post-XXXX"
            comment_id = node.get("data-comment-id")
            if comment_id is None:
                raw = node.get("id", "")
                comment_id = raw.replace("post-", "") if raw else None
            if comment_id is None:
                continue

            author_node = node.select_one(".author")
            message_node = node.select_one(".message")
            if not author_node or not message_node:
                continue

            posts.append({
                "id": int(comment_id),
                "name": author_node.get_text(strip=True),
                "message": message_node.decode_contents().strip(),
            })
        return posts

    def parse_page(self, url: str) -> list[dict]:
        html = self.fetch_html(url)
        return self.parse_html(html)

    def save_to_db(self, parsed_data: list[dict],
                   repository: DatabaseRepository) -> int:
        saved = 0
        for item in parsed_data:
            try:
                if repository.get_by_id(item["id"]) is None:
                    repository.add(item["id"], item["name"], item["message"])
                    saved += 1
            except Exception:
                continue
        return saved