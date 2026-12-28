import allure

import locators as loc
from pages.forgot_password_page import ForgotPasswordPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


@allure.epic("Stellar Burgers UI")
@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Переход на страницу восстановления пароля")
    def test_open_recovery_page(self, driver):
        main = MainPage(driver).open_main()
        login = main.open_login()
        login.open_forgot_password()

        assert "/forgot-password" in login.current_url()

    @allure.title("Ввод email и переход к сбросу пароля")
    def test_restore_email_opens_reset_page(self, driver, user):
        page = ForgotPasswordPage(driver).open("/forgot-password")
        page.restore(user["payload"]["email"])

        assert "/reset-password" in page.current_url()

    @allure.title("Показать пароль подсвечивает поле")
    def test_show_password_highlights_field(self, driver, user):
        page = ForgotPasswordPage(driver).open("/forgot-password")
        page.restore(user["payload"]["email"])
        page.show_password()

        assert "input_status_active" in page.password_input_class()
