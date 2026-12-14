import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from pages.calculator_page import CalculatorPage


class TestCalculator(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        options = Options()
        # options.add_argument("--headless")  # раскомментируйте для CI
        options.add_argument("--window-size=1280,900")
        cls.driver = webdriver.Chrome(options=options)
        cls.driver.implicitly_wait(0)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def setUp(self):
        self.page = CalculatorPage(self.driver)
        self.page.open()

    def tearDown(self):
        # Независимость тестов: каждый тест стартует с чистого URL
        self.driver.delete_all_cookies()

    # ---------- Арифметические операции ----------
    def test_addition(self):
        result = self.page.calculate(5, 3, "+")
        self.assertEqual(result, "5 + 3 = 8")

    def test_subtraction(self):
        result = self.page.calculate(10, 4, "-")
        self.assertEqual(result, "10 - 4 = 6")

    def test_multiplication(self):
        result = self.page.calculate(6, 7, "*")
        self.assertEqual(result, "6 * 7 = 42")

    def test_division(self):
        result = self.page.calculate(8, 2, "/")
        self.assertEqual(result, "8 / 2 = 4")

    def test_division_result_fractional(self):
        # AngularJS вернёт 2.5 (или похожий формат)
        result = self.page.calculate(5, 2, "/")
        self.assertTrue(result.endswith("= 2.5"), f"Получено: {result!r}")

    # ---------- Граничные значения ----------
    def test_zero_plus_zero(self):
        result = self.page.calculate(0, 0, "+")
        self.assertEqual(result, "0 + 0 = 0")

    def test_negative_numbers(self):
        result = self.page.calculate(-5, -7, "+")
        self.assertEqual(result, "-5 + -7 = -12")

    def test_large_numbers(self):
        result = self.page.calculate(1000000, 2000000, "+")
        self.assertEqual(result, "1000000 + 2000000 = 3000000")

    def test_multiplication_by_zero(self):
        result = self.page.calculate(12345, 0, "*")
        self.assertEqual(result, "12345 * 0 = 0")

    # ---------- Деление на ноль ----------
    def test_division_by_zero(self):
        result = self.page.calculate(5, 0, "/")
        # AngularJS обычно отображает Infinity
        self.assertIn("Infinity", result)

    # ---------- Кнопки +1 / -1 ----------
    def test_increment_a(self):
        self.page.enter_first_number(5).increment_a()
        self.assertEqual(self.page.get_a_value(), "6")

    def test_decrement_a(self):
        self.page.enter_first_number(5).decrement_a()
        self.assertEqual(self.page.get_a_value(), "4")

    def test_increment_b(self):
        self.page.enter_second_number(10).increment_b()
        self.assertEqual(self.page.get_b_value(), "11")

    def test_decrement_b(self):
        self.page.enter_second_number(10).decrement_b()
        self.assertEqual(self.page.get_b_value(), "9")

    # ---------- Смена операции ----------
    def test_change_operation(self):
        self.page.select_operation("*")
        self.assertEqual(self.page.get_operation_value(), "*")
        self.page.select_operation("/")
        self.assertEqual(self.page.get_operation_value(), "/")

    # ---------- Пересчёт при смене операции ----------
    def test_result_updates_when_operation_changes(self):
        self.page.enter_first_number(6).enter_second_number(2)
        self.page.select_operation("+")
        self.assertEqual(self.page.get_result_text(), "6 + 2 = 8")
        self.page.select_operation("*")
        self.assertEqual(self.page.get_result_text(), "6 * 2 = 12")


if __name__ == "__main__":
    unittest.main()