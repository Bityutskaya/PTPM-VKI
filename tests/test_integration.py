import unittest
from unittest.mock import Mock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from controller import TriangleController
from triangle_service import TriangleService
from database import TriangleDatabase


class TestFullCycleIntegration(unittest.TestCase):

    def test_full_cycle_calculate_save_and_retrieve(self):
        """Сквозной интеграционный тест: от первого ввода до работы кэша."""
        db = TriangleDatabase(":memory:")
        try:
            service = TriangleService()
            mock_io = Mock()
            mock_notifier = Mock()
            mock_notifier.send.return_value = True

            controller = TriangleController(mock_io, db, service, mock_notifier)

            # 1. Первый раз вводим данные (должно произойти вычисление)
            mock_io.get_input.side_effect = ["5", "5", "8"]
            result1 = controller.run()
            self.assertEqual(result1, "равнобедренный")

            # 2. Второй раз вводим ТЕ ЖЕ данные.
            # Подменяем сервис на Mock, чтобы убедиться, что он НЕ вызывается.
            controller.service = Mock()
            mock_io.get_input.side_effect = ["5", "5", "8"]
            result2 = controller.run()

            # Результат должен быть тот же
            self.assertEqual(result2, "равнобедренный")
            # Сервис вычислений не вызывался (сработал кэш из БД)
            controller.service.calculate.assert_not_called()

            # Проверка, что уведомления отправлялись дважды (за оба запуска)
            self.assertEqual(mock_notifier.send.call_count, 2)
        finally:
            db.close()