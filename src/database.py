import sqlite3


class TriangleDatabase:
    def __init__(self, db_path=":memory:"):
        self.connection = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS triangles (
                side1 REAL NOT NULL,
                side2 REAL NOT NULL,
                side3 REAL NOT NULL,
                triangle_type TEXT NOT NULL,
                error_message TEXT,
                PRIMARY KEY (side1, side2, side3)
            )
        """)
        self.connection.commit()

    def add(self, side1, side2, side3, triangle_type, error_message=None):
        cursor = self.connection.cursor()
        try:
            cursor.execute(
                "INSERT INTO triangles (side1, side2, side3, triangle_type, error_message) VALUES (?, ?, ?, ?, ?)",
                (side1, side2, side3, triangle_type, error_message)
            )
            self.connection.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def get(self, side1, side2, side3):
        cursor = self.connection.cursor()
        cursor.execute(
            "SELECT triangle_type, error_message FROM triangles WHERE side1=? AND side2=? AND side3=?",
            (side1, side2, side3)
        )
        row = cursor.fetchone()
        return row if row else None

    def delete(self, side1, side2, side3):
        cursor = self.connection.cursor()
        cursor.execute(
            "DELETE FROM triangles WHERE side1=? AND side2=? AND side3=?",
            (side1, side2, side3)
        )
        self.connection.commit()
        return cursor.rowcount > 0

    def close(self):
        self.connection.close()