import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
import locators as loc


class LoginPage(BasePage):
    @allure.step("Авторизоваться пользователем {email}")
    def login(self, email, password):
        self._type(loc.LOGIN_EMAIL, email)
        self._type(loc.LOGIN_PASSWORD, password)
        self._click(loc.LOGIN_SUBMIT)
        self.wait.until(EC.url_to_be(loc.BASE_URL + "/"))
        return self

    @allure.step("Перейти к восстановлению пароля")
    def open_forgot_password(self):
        self._click(loc.FORGOT_PASSWORD_LINK)
        return self
