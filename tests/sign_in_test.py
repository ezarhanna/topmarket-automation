import allure
import pytest

from tests.base_test import BaseTest
from data.test_data import TestData


class Test_Sign_In(BaseTest):

    @allure.title("Sign in with valid details")
    @allure.description("Sign in with an existing account and verify the user is logged in")
    def test_01_sign_in_valid(self):
        with allure.step("Open sign in form"):
            self.sign_in_page.open_sign_in_form()

        with allure.step("Enter email and password"):
            self.sign_in_page.sign_in(TestData.sign_in_info["email"],
                                      TestData.sign_in_info["password"])

        with allure.step("Verify user is signed in"):
            assert self.sign_in_page.is_signed_in(), "User is not signed in"

    @allure.title("Sign in with invalid details")
    @allure.description("Try to sign in with wrong data and verify an error message is shown")
    @pytest.mark.parametrize("email, password", [
        ("wrong@test.com", "Test1234!"),  # unregistered email
        (TestData.sign_in_info["email"], "WrongPass1"),  # wrong password
    ])
    def test_02_sign_in_invalid(self, email, password):
        with allure.step("Open sign in form"):
            self.sign_in_page.open_sign_in_form()

        with allure.step(f"Sign in with email='{email}'"):
            self.sign_in_page.sign_in(email, password)

        with allure.step("Verify error message appears"):
            assert self.sign_in_page.is_error_displayed(), "No error message for invalid sign in"

    @allure.title("Sign in with empty fields")
    @allure.description("Submit the sign in form empty and verify field validation appears")
    def test_03_sign_in_empty_fields(self):
        with allure.step("Open sign in form"):
            self.sign_in_page.open_sign_in_form()

        with allure.step("Submit empty form"):
            self.sign_in_page.sign_in("", "")

        with allure.step("Verify validation errors appear"):
            assert self.sign_in_page.is_email_error_displayed(), "No error for empty email"
            assert self.sign_in_page.is_password_error_displayed(), "No error for empty password"

