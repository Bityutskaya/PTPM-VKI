class TriangleController:
    def __init__(self, io, database, service, notifier):
        self.io = io
        self.database = database
        self.service = service      # <-- Вот наш класс вычислений
        self.notifier = notifier

    def run(self):
        s1 = self.io.get_input("Сторона A: ")
        s2 = self.io.get_input("Сторона B: ")
        s3 = self.io.get_input("Сторона C: ")

        try:
            a, b, c = float(s1), float(s2), float(s3)
        except (ValueError, TypeError):
            return "Ошибка: нечисловые данные"

        existing = self.database.get(a, b, c)
        if existing:
            triangle_type, error_message = existing
        else:
            triangle_type, error_message = self.service.calculate(a, b, c)
            self.database.add(a, b, c, triangle_type, error_message)

        result_message = f"Треугольник ({a}, {b}, {c}): {triangle_type}"
        if error_message:
            result_message += f" (ошибка: {error_message})"
        self.notifier.send(result_message)

        return triangle_type