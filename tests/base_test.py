import pytest

from pages.cart_page import CartPage
from pages.menu_page import MenuPage
from pages.profile_page import ProfilePage
from pages.register_page import  RegisterPage
from pages.sign_in_page import SignInPage
from pages.sign_out_page import SignOutPage


@pytest.mark.usefixtures("setup_driver_function")
class BaseTest:

    register_page:RegisterPage
    sign_in_page:SignInPage
    profile_page:ProfilePage
    menu_page:MenuPage
    cart_page:CartPage
    sign_out_page:SignOutPage


