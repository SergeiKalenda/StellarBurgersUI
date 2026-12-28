import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
import locators as loc


class AccountPage(BasePage):
    @allure.step("Открыть историю заказов")
    def open_order_history(self):
        self._click(loc.ORDER_HISTORY_LINK)
        self.wait_url_contains("/account/order-history")
        return self

    def wait_text(self, fragment):
        self.wait.until(
            lambda d: fragment in d.find_element(By.TAG_NAME, "body").text
        )
        return self

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self._click(loc.LOGOUT_BUTTON)
        self.wait_url_contains("/login")
        return self

    def history_card_numbers(self):
        return [
            card.text
            for card in self.wait.until(
                lambda d: d.find_elements(*loc.ORDER_HISTORY_CARDS) or False
            )
        ]

    def page_text(self):
        return self.driver.find_element(By.TAG_NAME, "body").text
