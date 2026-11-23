import unittest
from unittest.mock import Mock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from controller import TriangleController
from triangle_service import TriangleService
from database import TriangleDatabase


class TestTriangleControllerIntegration(unittest.TestCase):

    def setUp(self):
        # Настоящая БД (в памяти) и настоящий сервис вычислений
        self.db = TriangleDatabase(":memory:")
        self.service = TriangleService()

        # 🔧 ЗАГЛУШКИ (Mocks) для изоляции от пользователя и сети
        self.mock_io = Mock()  # Заглушка для ввода данных
        self.mock_notifier = Mock()  # Заглушка для "отправки email"
        self.mock_notifier.send.return_value = True

        # Собираем контроллер вместе
        self.controller = TriangleController(
            io=self.mock_io,
            database=self.db,
            service=self.service,
            notifier=self.mock_notifier
        )

    def tearDown(self):
        self.db.close()

    def test_controller_calculates_and_saves_to_db(self):
        """Интеграция 1: Проверяем путь от ввода данных до сохранения в БД."""
        # Настраиваем заглушку ввода: пользователь "вводит" 3, 3, 3
        self.mock_io.get_input.side_effect = ["3", "3", "3"]

        result = self.controller.run()

        # 1. Проверяем, что вернулся правильный тип
        self.assertEqual(result, "равносторонний")
        # 2. Проверяем, что запись реально появилась в БД
        saved = self.db.get(3.0, 3.0, 3.0)
        self.assertEqual(saved, ("равносторонний", None))
        # 3. Проверяем, что было отправлено уведомление
        self.mock_notifier.send.assert_called_once()
        # 4. Проверяем, что ввод запрашивался ровно 3 раза
        self.assertEqual(self.mock_io.get_input.call_count, 3)

    def test_controller_uses_cache_from_db(self):
        """Интеграция 2: Если данные есть в БД, сервис вычислений НЕ вызывается."""
        # Заранее кладем "фейковые" данные в БД
        self.db.add(3.0, 3.0, 3.0, "кешированный_тип", None)

        # Подменяем сервис на заглушку, чтобы проверить, вызывается ли он
        self.controller.service = Mock()
        self.mock_io.get_input.side_effect = ["3", "3", "3"]

        result = self.controller.run()

        # Вернулся результат из БД, а не из сервиса
        self.assertEqual(result, "кешированный_тип")
        # ⚡ САМАЯ ВАЖНАЯ ПРОВЕРКА: сервис вычислений даже не запускался!
        self.controller.service.calculate.assert_not_called()
        # Уведомление при этом отправилось
        self.mock_notifier.send.assert_called_once()

    def test_controller_sends_notification_with_correct_message(self):
        """Интеграция 3: Проверяем, что в 'email' улетело правильное сообщение."""
        self.mock_io.get_input.side_effect = ["3", "4", "5"]

        self.controller.run()

        self.mock_notifier.send.assert_called_once()
        # Достаем текст сообщения, которое передали в заглушку отправки
        sent_message = self.mock_notifier.send.call_args[0][0]

        # Проверяем, что там есть нужные данные
        self.assertIn("разносторонний", sent_message)
        self.assertIn("3", sent_message)
        self.assertIn("4", sent_message)
        self.assertIn("5", sent_message)

    def test_controller_handles_invalid_input(self):
        """Интеграция 4: Нечисловой ввод не должен ломать контроллер."""
        self.mock_io.get_input.side_effect = ["abc", "3", "3"]

        result = self.controller.run()

        # Проверяем, что вернулась ошибка
        self.assertEqual(result, "Ошибка: нечисловые данные")
        # Уведомление при ошибке не отправляется
        self.mock_notifier.send.assert_not_called()