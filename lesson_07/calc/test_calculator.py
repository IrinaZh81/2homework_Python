from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from calculator_page import CalculatorPage


def test_slow_calculator():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    calculator = CalculatorPage(driver)

    try:
        print("Открываю страницу калькулятора...")
        calculator.open("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

        print("Устанавливаю задержку 45 секунд...")
        calculator.set_delay(45)

        print("Выполняю операцию 7 + 8 = ...")
        calculator.perform_calculation("7+8=")

        print("Ожидаю результат 15 (максимум 46 секунд)...")
        result = calculator.wait_for_result("15", timeout=46)

        assert result == "15", f"Ожидался результат '15', но получен '{result}'"
        print("✓ Тест пройден: результат 15 отобразился корректно")

    except Exception as e:
        print(f"✗ Тест не пройден: {e}")
        raise
    finally:
        driver.quit()


if __name__ == "__main__":
    test_slow_calculator()