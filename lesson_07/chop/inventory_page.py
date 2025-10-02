from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver

    def add_backpack_to_cart(self):
        add_to_cart_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.ID, "add-to-cart-sauce-labs-backpack"))
        )
        add_to_cart_button.click()
        return self

    def add_bolt_t_shirt_to_cart(self):
        add_to_cart_button = self.driver.find_element(By.ID, "add-to-cart-sauce-labs-bolt-t-shirt")
        add_to_cart_button.click()
        return self

    def add_onesie_to_cart(self):
        add_to_cart_button = self.driver.find_element(By.ID, "add-to-cart-sauce-labs-onesie")
        add_to_cart_button.click()
        return self

    def go_to_cart(self):
        cart_icon = self.driver.find_element(By.CLASS_NAME, "shopping_cart_link")
        cart_icon.click()
        # Импортируем здесь чтобы избежать циклических зависимостей
        from cart_page import CartPage
        return CartPage(self.driver)