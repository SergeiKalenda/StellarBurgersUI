import allure

from api_helpers import create_order
from pages.account_page import AccountPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@allure.epic("Stellar Burgers UI")
@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Клик по заказу открывает окно с деталями")
    def test_order_details_open(self, driver):
        page = OrderFeedPage(driver).open("/feed").wait_loaded()
        page.open_first_order()
        text = page.order_modal_text()

        assert text != ""

    @allure.title("Заказ пользователя отображается в истории и ленте")
    def test_user_order_displayed_in_history_and_feed(self, driver, user):
        number = str(create_order(user["token"], user["ingredient_ids"]))
        MainPage(driver).open_main().open_login()
        LoginPage(driver).login(
            user["payload"]["email"], user["payload"]["password"]
        )
        MainPage(driver).open_account()
        account = AccountPage(driver)
        account.open_order_history()
        account.wait_text(number)
        history_text = account.page_text()
        MainPage(driver).open_feed()
        feed = OrderFeedPage(driver).wait_loaded()
        feed_text = feed.feed_order_numbers()

        assert number in history_text
        assert number in feed_text

    @allure.title("Счётчик «Выполнено за всё время» увеличивается")
    def test_total_done_counter_increases(self, driver, user):
        page = OrderFeedPage(driver).open("/feed").wait_loaded()
        before = page.total_done()
        create_order(user["token"], user["ingredient_ids"])
        page.refresh()
        after = page.total_done()

        assert after > before

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается")
    def test_today_done_counter_increases(self, driver, user):
        page = OrderFeedPage(driver).open("/feed").wait_loaded()
        before = page.today_done()
        create_order(user["token"], user["ingredient_ids"])
        page.refresh()
        after = page.today_done()

        assert after > before

    @allure.title("Номер нового заказа появляется в разделе «В работе»")
    def test_new_order_appears_in_working_section(self, driver, user):
        number = str(create_order(user["token"], user["ingredient_ids"]))
        page = OrderFeedPage(driver).open("/feed").wait_loaded()
        page.wait_order_in_working(number)
        working = "".join(page.working_order_numbers())

        assert number in working
