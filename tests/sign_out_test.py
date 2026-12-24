import time
import allure
import pytest

from tests.base_test import BaseTest
from data.test_data import TestData


@pytest.mark.usefixtures("setup_driver_function")
class TestSignOut(BaseTest):


    @allure.title("Sign out")
    @allure.description("Sign in with a valid account, sign out and verify the user is signed out")
    def test_sign_out(self):
        with allure.step("Open sign in form"):
            self.sign_out_page.open_sign_in_form()
        with allure.step("Sign in with valid details"):
            self.sign_out_page.sign_in(TestData.sign_in_info["email"],
                                      TestData.sign_in_info["password"])
        with allure.step("Verify user is signed in"):
            assert self.sign_out_page.is_signed_in(), "Precondition failed: user is not signed in"
        with allure.step("Sign out"):
            self.sign_out_page.sign_out()
        with allure.step("Verify user is signed out"):
            assert self.sign_out_page.is_signed_out(), "User is still signed in - 'Sign in' button not shown"