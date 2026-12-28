import shutil
import tempfile

import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from api_helpers import BASE_URL, get_ingredient_ids, make_user, register_user
from pages.login_page import LoginPage
from pages.main_page import MainPage


@pytest.fixture(params=["chrome", "firefox"], ids=["chrome", "firefox"])
def driver(request):
    profile_dir = None
    if request.param == "chrome":
        options = ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1440,1100")
        options.add_argument("--disable-gpu")
        browser = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        options.add_argument("-headless")
        options.add_argument("--width=1440")
        options.add_argument("--height=1100")
        profile_dir = tempfile.mkdtemp(prefix="stellar_firefox_")
        options.add_argument("-profile")
        options.add_argument(profile_dir)
        options.set_preference("browser.sessionstore.resume_from_crash", False)
        options.set_preference("browser.startup.page", 0)
        browser = webdriver.Firefox(options=options)
    try:
        browser.set_page_load_timeout(30)
        yield browser
    finally:
        browser.quit()
        if profile_dir is not None:
            shutil.rmtree(profile_dir, ignore_errors=True)


@pytest.fixture
def user():
    payload = make_user()
    response = register_user(payload)
    user_data = {
        "payload": payload,
        "token": response.get("accessToken"),
        "ingredient_ids": get_ingredient_ids(),
    }
    yield user_data
    requests.delete(
        f"{BASE_URL}/auth/user",
        headers={"Authorization": user_data["token"]},
        timeout=30,
    )


@pytest.fixture
def authorized_driver(driver, user):
    MainPage(driver).open_main().open_login()
    LoginPage(driver).login(
        user["payload"]["email"], user["payload"]["password"]
    )
    return driver
