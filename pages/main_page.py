import allure
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
import locators as loc
from pages.login_page import LoginPage


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open_main(self):
        return self.open("/")

    @allure.step("Войти через кнопку «Войти в аккаунт»")
    def open_login(self):
        self._click(loc.LOGIN_ACCOUNT_BUTTON)
        return LoginPage(self.driver)

    @allure.step("Перейти в «Ленту Заказов»")
    def open_feed(self):
        self._click(loc.FEED_LINK)
        return self

    @allure.step("Перейти в «Личный Кабинет»")
    def open_account(self):
        self._click(loc.ACCOUNT_LINK)
        self.wait.until(EC.url_contains("/account/profile"))
        return self

    @allure.step("Перейти в «Конструктор»")
    def open_constructor(self):
        self._click(loc.CONSTRUCTOR_LINK)
        return self

    @allure.step("Открыть детали ингредиента {name}")
    def open_ingredient_details(self, name):
        self._click(self._with_params(loc.INGREDIENT_CARD, name=name))
        return self

    @allure.step("Закрыть модальное окно ингредиента")
    def close_ingredient_modal(self):
        self._click(loc.MODAL_CLOSE_BUTTON)
        self.wait.until(EC.invisibility_of_element_located(loc.INGREDIENT_DETAILS_TITLE))
        return self

    @allure.step("Добавить ингредиент {name}")
    def add_ingredient(self, name):
        counter_locator = self._with_params(loc.INGREDIENT_COUNTER, name=name)
        before = int(self._text(counter_locator))
        source = self._visible(
            self._with_params(loc.INGREDIENT_CARD, name=name)
        )
        target = self._visible(loc.BASKET)
        self.driver.execute_script(
            """
            const source = arguments[0];
            const target = arguments[1];
            const dataTransfer = new DataTransfer();
            for (const [type, el] of [
                ['dragstart', source], ['dragenter', target],
                ['dragover', target], ['drop', target], ['dragend', source]
            ]) {
                el.dispatchEvent(new DragEvent(type, {
                    bubbles: true, cancelable: true, dataTransfer: dataTransfer
                }));
            }
            """,
            source,
            target,
        )
        self.wait.until(
            lambda d: int(d.find_element(*counter_locator).text) > before
        )
        return self

    def ingredient_details_title(self):
        return self._text(loc.INGREDIENT_DETAILS_TITLE)

    def is_ingredient_details_open(self):
        return any(
            element.is_displayed()
            for element in self.driver.find_elements(*loc.INGREDIENT_DETAILS_TITLE)
        )

    def ingredient_counter(self, name):
        return int(self._text(self._with_params(loc.INGREDIENT_COUNTER, name=name)))

    @allure.step("Оформить заказ")
    def place_order(self):
        self._click(loc.ORDER_BUTTON)
        return self

    def order_number(self):
        return self._text(loc.ORDER_NUMBER_IN_MODAL)
