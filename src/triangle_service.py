from lab1 import process_triangle


class TriangleService:
    """Класс вычислений. Использует функцию из ЛР1 (lab1.py)."""

    def calculate(self, s1, s2, s3):
        # Вызываем вашу родную функцию из lab1.py
        kind, _vertices = process_triangle(s1, s2, s3)

        # Если вернулась пустая строка (баг ЛР2) или "не треугольник"
        if kind == "" or kind == "не треугольник":
            return "не треугольник", "Ошибка валидации"

        return kind, None