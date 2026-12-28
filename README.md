# UI-тесты Stellar Burgers

Кроссбраузерные UI-тесты учебного сервиса Stellar Burgers:
`https://qa-stellarburgers.education-services.ru`.
Стек: Python, Selenium WebDriver, pytest, allure-pytest. Браузеры: Google Chrome и Mozilla Firefox.

## Page Object

- `pages/base_page.py` — `BasePage`: ожидания, клики, ввод, URL, скриншоты.
- `pages/main_page.py` — `MainPage`: конструктор, ингредиенты, кнопки заказа, навигация.
- `pages/login_page.py` — `LoginPage`: авторизация и переход к восстановлению пароля.
- `pages/forgot_password_page.py` — `ForgotPasswordPage`: отправка email и показ пароля.
- `pages/register_page.py` — `RegisterPage`.
- `pages/account_page.py` — `AccountPage`: профиль, история заказов, выход.
- `pages/order_feed_page.py` — `OrderFeedPage`: лента, счётчики, заказы в работе.

Локаторы находятся в `locators.py`. Тестовый пользователь создаётся через API (`api_helpers.py`).

## Тесты

- `TestPasswordRecovery`: переход к восстановлению, отправка email, подсветка поля при показе пароля.
- `TestAccount`: переход в личный кабинет, история заказов, выход.
- `TestMain`: конструктор, лента заказов, модальное окно ингредиента и его закрытие, увеличение каунтера, оформление заказа.
- `TestOrderFeed`: детали заказа, заказ пользователя в истории и ленте, увеличение счётчиков за всё время и за сегодня, номер заказа в разделе «В работе».

Каждый тест запускается в Chrome и Firefox (параметризация фикстуры `driver`), всего 34 теста.

## Запуск

```powershell
py -m pip install -r requirements.txt
py -m pytest -v
```

Генерация Allure-отчёта:

```powershell
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Готовый отчёт: `allure-report/index.html`.

## Результат локального прогона

`34 passed in 186.52s` — Chrome и Firefox; Allure: 34 passed, 0 failed, 0 skipped.
