from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:
    """Page Object для https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"""

    URL = "https://www.globalsqa.com/angularJs-protractor/SimpleCalculator/"

    # Приватные локаторы (кортежи By)
    _INPUT_A = (By.CSS_SELECTOR, "input[ng-model='a']")
    _INPUT_B = (By.CSS_SELECTOR, "input[ng-model='b']")
    _INC_A = (By.XPATH, "//button[normalize-space()='+1' and @ng-click='inca()']")
    _DEC_A = (By.XPATH, "//button[normalize-space()='-1' and @ng-click='deca()']")
    _INC_B = (By.XPATH, "//button[normalize-space()='+1' and @ng-click='incb()']")
    _DEC_B = (By.XPATH, "//button[normalize-space()='-1' and @ng-click='decb()']")
    _OPERATION_SELECT = (By.CSS_SELECTOR, "select[ng-model='operation']")
    _RESULT = (By.CSS_SELECTOR, "b.result")

    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    # ---------- Навигация ----------
    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located(self._INPUT_A))
        return self

    # ---------- Вспомогательные ----------
    def _clear_and_type(self, locator, value):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.clear()
        element.send_keys(str(value))

    # ---------- Действия с полями ----------
    def enter_first_number(self, value):
        self._clear_and_type(self._INPUT_A, value)
        return self

    def enter_second_number(self, value):
        self._clear_and_type(self._INPUT_B, value)
        return self

    # ---------- Кнопки +1 / -1 ----------
    def increment_a(self):
        self.wait.until(EC.element_to_be_clickable(self._INC_A)).click()
        return self

    def decrement_a(self):
        self.wait.until(EC.element_to_be_clickable(self._DEC_A)).click()
        return self

    def increment_b(self):
        self.wait.until(EC.element_to_be_clickable(self._INC_B)).click()
        return self

    def decrement_b(self):
        self.wait.until(EC.element_to_be_clickable(self._DEC_B)).click()
        return self

    # ---------- Операция ----------
    def select_operation(self, operation: str):
        """operation: '+', '-', '*', '/'"""
        select_element = self.wait.until(
            EC.presence_of_element_located(self._OPERATION_SELECT)
        )
        Select(select_element).select_by_value(operation)
        return self

    # ---------- Получение данных ----------
    def get_result_text(self) -> str:
        return self.wait.until(
            EC.visibility_of_element_located(self._RESULT)
        ).text.strip()

    def get_a_value(self) -> str:
        return self.driver.find_element(*self._INPUT_A).get_attribute("value")

    def get_b_value(self) -> str:
        return self.driver.find_element(*self._INPUT_B).get_attribute("value")

    def get_operation_value(self) -> str:
        select_element = self.driver.find_element(*self._OPERATION_SELECT)
        return Select(select_element).first_selected_option.get_attribute("value")

    # ---------- Высокоуровневый сценарий ----------
    def calculate(self, a, b, operation: str) -> str:
        """Полный сценарий: ввести числа, выбрать операцию, вернуть текст результата."""
        self.enter_first_number(a)
        self.enter_second_number(b)
        self.select_operation(operation)
        return self.get_result_text()