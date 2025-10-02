from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.actions = ActionChains(driver)

        self.delay_input = (By.CSS_SELECTOR, "#delay")
        self.screen = (By.CLASS_NAME, "screen")
        self.buttons = {
            '0': (By.XPATH, "//span[text()='0']"),
            '1': (By.XPATH, "//span[text()='1']"),
            '2': (By.XPATH, "//span[text()='2']"),
            '3': (By.XPATH, "//span[text()='3']"),
            '4': (By.XPATH, "//span[text()='4']"),
            '5': (By.XPATH, "//span[text()='5']"),
            '6': (By.XPATH, "//span[text()='6']"),
            '7': (By.XPATH, "//span[text()='7']"),
            '8': (By.XPATH, "//span[text()='8']"),
            '9': (By.XPATH, "//span[text()='9']"),
            '+': (By.XPATH, "//span[text()='+']"),
            '-': (By.XPATH, "//span[text()='-']"),
            '*': (By.XPATH, "//span[text()='×']"),
            '/': (By.XPATH, "//span[text()='÷']"),
            '=': (By.XPATH, "//span[text()='=']"),
            'C': (By.XPATH, "//span[text()='C']")
        }

    def open(self, url):
        self.driver.get(url)
        self.driver.maximize_window()
        self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
        return self

    def set_delay(self, delay_seconds):
        delay_field = self.wait.until(EC.element_to_be_clickable(self.delay_input))
        delay_field.clear()
        delay_field.send_keys(str(delay_seconds))
        return self

    def click_button(self, button):
        if button in self.buttons:
            button_element = self.wait.until(EC.element_to_be_clickable(self.buttons[button]))
            self.actions.move_to_element(button_element).click().perform()
        else:
            raise ValueError(f"Кнопка '{button}' не найдена")
        return self

    def perform_calculation(self, expression):
        for char in expression:
            self.click_button(char)
        return self

    def wait_for_result(self, expected_result, timeout=60):
        result_wait = WebDriverWait(self.driver, timeout)
        result_wait.until(EC.text_to_be_present_in_element(self.screen, str(expected_result)))
        result_element = self.driver.find_element(*self.screen)
        return result_element.text