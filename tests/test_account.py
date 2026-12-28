import allure

from pages.account_page import AccountPage
from pages.main_page import MainPage


@allure.epic("Stellar Burgers UI")
@allure.feature("Личный кабинет")
class TestAccount:
    @allure.title("Переход в личный кабинет")
    def test_open_account(self, authorized_driver):
        page = MainPage(authorized_driver).open_account()

        assert "/account/profile" in page.current_url()

    @allure.title("Переход в историю заказов")
    def test_open_order_history(self, authorized_driver):
        MainPage(authorized_driver).open_account()
        page = AccountPage(authorized_driver).open_order_history()

        assert "/account/order-history" in page.current_url()

    @allure.title("Выход из аккаунта")
    def test_logout(self, authorized_driver):
        MainPage(authorized_driver).open_account()
        page = AccountPage(authorized_driver).logout()

        assert "/login" in page.current_url()
