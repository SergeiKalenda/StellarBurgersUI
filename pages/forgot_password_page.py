import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
import locators as loc


class ForgotPasswordPage(BasePage):
    @allure.step("Отправить email для восстановления пароля")
    def restore(self, email):
        self._type(loc.RECOVERY_EMAIL, email)
        self._click(loc.RESTORE_BUTTON)
        self.wait_url_contains("/reset-password")
        return self

    @allure.step("Показать пароль на странице сброса")
    def show_password(self):
        self._click(loc.SHOW_PASSWORD_BUTTON)
        return self

    def password_input_class(self):
        return (
            self._visible(loc.RESET_PASSWORD_INPUT)
            .find_element(By.XPATH, "..")
            .get_attribute("class")
        )
