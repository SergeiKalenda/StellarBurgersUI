import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import locators as loc


class BasePage:
    TIMEOUT = 15

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, self.TIMEOUT)

    def open(self, path=""):
        self.driver.get(loc.BASE_URL + path)
        return self

    def _with_params(self, locator, **params):
        by, value = locator
        return by, value.format(**params)

    def _visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def _click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        self.driver.execute_script("arguments[0].click();", element)

    def _type(self, locator, text):
        self._visible(locator).send_keys(text)

    def _text(self, locator):
        return self._visible(locator).text.strip()

    def current_url(self):
        return self.driver.current_url

    def wait_url_contains(self, fragment):
        self.wait.until(EC.url_contains(fragment))

    def refresh(self):
        self.driver.refresh()
        return self

    def attach_screenshot(self, name):
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )
