import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
import locators as loc


class OrderFeedPage(BasePage):
    @allure.step("Дождаться загрузки ленты заказов")
    def wait_loaded(self):
        self._visible(loc.FEED_TITLE)
        return self

    @allure.step("Открыть первый заказ в ленте")
    def open_first_order(self):
        self._click(loc.FEED_FIRST_ORDER)
        return self

    def total_done(self):
        return int(self._text(loc.TOTAL_DONE).replace(" ", ""))

    def today_done(self):
        return int(self._text(loc.TODAY_DONE).replace(" ", ""))

    def working_order_numbers(self):
        return [
            element.text.strip()
            for element in self.driver.find_elements(*loc.WORKING_ORDERS)
        ]

    def wait_order_in_working(self, number):
        def order_is_visible(driver):
            numbers = "".join(
                element.text.strip()
                for element in driver.find_elements(*loc.WORKING_ORDERS)
            )
            if number in numbers:
                return True
            driver.refresh()
            return False

        self.wait.until(order_is_visible)
        return self

    def feed_order_numbers(self):
        return self.driver.find_element(By.TAG_NAME, "body").text

    def order_modal_text(self):
        return self._text(loc.ORDER_MODAL)
