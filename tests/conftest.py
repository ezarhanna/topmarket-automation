import time

import pytest
from selenium import webdriver

from pages.cart_page import CartPage
from pages.menu_page import MenuPage
from pages.profile_page import ProfilePage
from pages.register_page import RegisterPage
from pages.sign_in_page import SignInPage
from pages.sign_out_page import SignOutPage


@pytest.fixture(scope="function")
def setup_driver_function(request):
    request.cls.driver = webdriver.Chrome()
    request.cls.driver.maximize_window()
    request.cls.driver.get("https://www.topmarket.co.il/en/")
    request.cls.register_page = RegisterPage(request.cls.driver)
    request.cls.sign_in_page = SignInPage(request.cls.driver)
    request.cls.profile_page = ProfilePage(request.cls.driver)
    request.cls.menu_page = MenuPage(request.cls.driver)
    request.cls.cart_page = CartPage(request.cls.driver)
    request.cls.sign_out_page = SignOutPage(request.cls.driver)

    yield
    request.cls.driver.quit()

@pytest.fixture(scope="class")
def setup_class(request):
    request.cls.driver = webdriver.Chrome()
    request.cls.driver.maximize_window()
    request.cls.driver.get("https://www.topmarket.co.il/en/")
    request.cls.register_page = RegisterPage(request.cls.driver)
    request.cls.sign_in_page = SignInPage(request.cls.driver)
    request.cls.profile_page = ProfilePage(request.cls.driver)
    request.cls.menu_page = MenuPage(request.cls.driver)
    request.cls.cart_page = CartPage(request.cls.driver)
    request.cls.sign_out_page = SignOutPage(request.cls.driver)
    yield
    request.cls.driver.quit()
@pytest.fixture
def new_user(request):
    email = f"user{int(time.time())}@test.com"
    password = "Test1234!"
    page = request.cls.register_page
    page.register("0501234567", email, password, password)
    request.cls.sign_in_page.sign_out()

    return {"email": email, "password": password}
