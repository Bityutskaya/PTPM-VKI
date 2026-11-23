import unittest
import sys
import os

# Настройка путей для импорта из папки src
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from database import TriangleDatabase


class TestTriangleDatabase(unittest.TestCase):

    def setUp(self):
        # Создаем новую БД в оперативной памяти для каждого теста
        self.db = TriangleDatabase(":memory:")

    def tearDown(self):
        # Закрываем БД после каждого теста
        self.db.close()

    def test_add_and_get(self):
        # Добавляем запись
        self.assertTrue(self.db.add(3, 3, 3, "равносторонний"))
        # Проверяем, что она успешно достается
        result = self.db.get(3, 3, 3)
        self.assertEqual(result, ("равносторонний", None))

    def test_add_duplicate_returns_false(self):
        # Добавляем запись первый раз
        self.db.add(3, 3, 3, "равносторонний")
        # Пытаемся добавить такую же запись второй раз
        self.assertFalse(self.db.add(3, 3, 3, "равносторонний"))

    def test_get_missing_returns_none(self):
        # Пытаемся достать то, чего нет
        self.assertIsNone(self.db.get(9, 9, 9))

    def test_delete_existing(self):
        # Добавляем и удаляем
        self.db.add(3, 3, 3, "равносторонний")
        self.assertTrue(self.db.delete(3, 3, 3))
        # Проверяем, что после удаления ничего нет
        self.assertIsNone(self.db.get(3, 3, 3))

    def test_delete_missing_returns_false(self):
        # Пытаемся удалить то, чего нет
        self.assertFalse(self.db.delete(9, 9, 9))