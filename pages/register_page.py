import allure

from pages.base_page import BasePage


class RegisterPage(BasePage):
    """Page Object страницы регистрации; используется для переходов."""

    @allure.step("Открыть страницу регистрации")
    def open_register(self):
        return self.open("/register")
