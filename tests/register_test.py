import time
import allure
import pytest

from tests.base_test import BaseTest
from data.test_data import TestData

@pytest.mark.usefixtures("setup_driver_function")
class Test_Register(BaseTest):

    @allure.title("Register with valid details")
    @allure.description("Open the register form, fill valid details and verify the account is created")
    def test_01_register_valid(self):
        email = f"user{int(time.time())}@test.com"   # unique every run
        phone, _, password, confirm = TestData.register_info

        with allure.step("Open register form"):
            self.register_page.open_register_form()

        with allure.step("Fill register form"):
            self.register_page.fill_form(phone, email, password, confirm)

        with allure.step("Submit"):
            self.register_page.submit()

        with allure.step("fill profile name "):
            self.register_page.contact_info("main")

        with allure.step("save info "):
            self.register_page.save_prof()

    @allure.title("Register with invalid details")
    @allure.description("Try to register with invalid data and verify the correct field error appears")
    @pytest.mark.parametrize("email, password, confirm, field", [
        ("bad-email", "Test1234!", "Test1234!", "email"),  # invalid email format
        ("", "Test1234!", "Test1234!", "email"),  # empty email
        ("user@test.com", "Test1234!", "Different1!", "confirm"),  # passwords don't match
    ])
    def test_02_register_invalid(self, email, password, confirm, field):
        with allure.step("Open register form"):
            self.register_page.open_register_form()
        with allure.step(f"Fill form with email='{email}'"):
            self.register_page.fill_form("0501234567", email, password, confirm)
        with allure.step("Submit"):
            self.register_page.submit()
        with allure.step(f"Verify error appears under the '{field}' field"):
            assert self.register_page.is_field_error_displayed(field), f"No error shown for '{field}'"


