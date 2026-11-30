import sqlite3


class DatabaseRepository:
    MAX_NAME_LEN = 256
    MAX_MESSAGE_LEN = 8096

    def __init__(self, db_path: str = ":memory:"):
        self.db_path = db_path
        self.connection = sqlite3.connect(db_path)
        self.connection.row_factory = sqlite3.Row
        self._create_table()

    def _create_table(self):
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id      INTEGER PRIMARY KEY,
                name    TEXT NOT NULL,
                message TEXT NOT NULL
            )
        """)
        self.connection.commit()

    @staticmethod
    def _validate_str(value, field, max_len):
        if not isinstance(value, str):
            raise TypeError(f"{field} должен быть строкой")
        if len(value) > max_len:
            raise ValueError(f"{field} превышает {max_len} символов")

    @staticmethod
    def _row_to_dict(row):
        return dict(row) if row is not None else None

    def get_by_id(self, comment_id: int):
        cur = self.connection.execute(
            "SELECT id, name, message FROM comments WHERE id = ?",
            (comment_id,),
        )
        return self._row_to_dict(cur.fetchone())

    def get_by_name(self, username: str):
        cur = self.connection.execute(
            "SELECT id, name, message FROM comments WHERE name = ?",
            (username,),
        )
        return [dict(r) for r in cur.fetchall()]

    def add(self, comment_id: int, username: str, message: str) -> bool:
        if not isinstance(comment_id, int):
            raise TypeError("comment_id должен быть int")
        self._validate_str(username, "name", self.MAX_NAME_LEN)
        self._validate_str(message, "message", self.MAX_MESSAGE_LEN)
        try:
            self.connection.execute(
                "INSERT INTO comments (id, name, message) VALUES (?, ?, ?)",
                (comment_id, username, message),
            )
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            raise

    def update(self, comment_id: int, new_message: str) -> bool:
        self._validate_str(new_message, "message", self.MAX_MESSAGE_LEN)
        cur = self.connection.execute(
            "UPDATE comments SET message = ? WHERE id = ?",
            (new_message, comment_id),
        )
        self.connection.commit()
        if cur.rowcount == 0:
            raise LookupError(f"Запись с id={comment_id} не найдена")
        return True

    def delete(self, comment_id: int) -> bool:
        cur = self.connection.execute(
            "DELETE FROM comments WHERE id = ?", (comment_id,)
        )
        self.connection.commit()
        return cur.rowcount > 0

    def close(self):
        self.connection.close()