import pytest


class TestSauceDemoPurchase:
    def test_complete_purchase_flow(self, driver):
        # Импортируем все классы внутри метода
        from login_page import LoginPage

        # Создание объекта страницы авторизации
        login_page = LoginPage(driver)

        # Открытие сайта и авторизация
        inventory_page = (login_page.open()
                          .enter_username("standard_user")
                          .enter_password("secret_sauce")
                          .click_login())

        # Добавление товаров в корзину
        (inventory_page.add_backpack_to_cart()
         .add_bolt_t_shirt_to_cart()
         .add_onesie_to_cart())

        # Переход в корзину
        cart_page = inventory_page.go_to_cart()

        # Нажатие кнопки Checkout
        checkout_page = cart_page.click_checkout()

        # Заполнение формы данными
        (checkout_page.fill_first_name("John")
         .fill_last_name("Doe")
         .fill_postal_code("12345")
         .click_continue())

        # Получение итоговой стоимости
        total_price = checkout_page.get_total_price()

        # Проверка итоговой суммы
        assert total_price == "58.29", f"Expected $58.29, but got ${total_price}"