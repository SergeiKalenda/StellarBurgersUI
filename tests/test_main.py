import allure

from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

BUN = "Краторная булка N-200i"
SAUCE = "Соус Spicy-X"


@allure.epic("Stellar Burgers UI")
@allure.feature("Основной функционал")
class TestMain:
    @allure.title("Переход по клику на «Конструктор»")
    def test_open_constructor(self, driver):
        main = MainPage(driver).open_main()
        main.open_feed()
        OrderFeedPage(driver).wait_loaded()
        main.open_constructor()

        assert main.current_url().rstrip("/") == "https://qa-stellarburgers.education-services.ru"

    @allure.title("Переход по клику на «Лента Заказов»")
    def test_open_order_feed(self, driver):
        page = MainPage(driver).open_main().open_feed()
        OrderFeedPage(driver).wait_loaded()

        assert "/feed" in page.current_url()

    @allure.title("Клик по ингредиенту открывает окно с деталями")
    def test_ingredient_details_open(self, driver):
        page = MainPage(driver).open_main()
        page.open_ingredient_details(BUN)

        assert page.ingredient_details_title() == "Детали ингредиента"

    @allure.title("Окно с деталями ингредиента закрывается по крестику")
    def test_ingredient_details_close(self, driver):
        page = MainPage(driver).open_main()
        page.open_ingredient_details(BUN)
        page.close_ingredient_modal()

        assert page.is_ingredient_details_open() is False

    @allure.title("Добавление ингредиента увеличивает его каунтер")
    def test_add_ingredient_increases_counter(self, driver):
        page = MainPage(driver).open_main()
        before = page.ingredient_counter(SAUCE)
        page.add_ingredient(SAUCE)
        after = page.ingredient_counter(SAUCE)

        assert after == before + 1

    @allure.title("Авторизованный пользователь оформляет заказ")
    def test_authorized_user_places_order(self, authorized_driver):
        page = MainPage(authorized_driver).open_main()
        page.add_ingredient(BUN)
        page.add_ingredient(SAUCE)
        page.place_order()
        number = page.order_number()

        assert number.isdigit()
