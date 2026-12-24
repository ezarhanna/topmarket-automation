import allure
import pytest
from tests.base_test import BaseTest
from data.test_data import TestData



class Test_Profile(BaseTest):

    def sign_in(self):
        self.sign_in_page.open_sign_in_form()
        self.sign_in_page.sign_in(TestData.sign_in_info["email"], TestData.sign_in_info["password"])
        assert self.sign_in_page.is_signed_in(), "Precondition failed: could not sign in"

    @allure.title("Update first name, last name and phone")
    @allure.description("Change first name, last name and phone in the profile and verify they are saved")
    @pytest.mark.parametrize("name, last_name", [
        ("John", "Smith"),
        ("Test", "User"),
        ("Ezar", "Hanna"),  # last, so your real name stays on the account
    ])
    def test_01_update_profile(self, name, last_name):
        phone = TestData.profile_phone

        with allure.step("Sign in"):
            self.sign_in()
        with allure.step("Open profile page"):
            self.profile_page.open_profile()
        with allure.step(f"Change name to '{name} {last_name}', phone to '{phone}' and save"):
            self.profile_page.update_full_name(name, last_name, phone)
        with allure.step("Verify saved"):
            assert self.profile_page.is_saved(), "No success message"
            assert self.profile_page.get_first_name() == name
            assert self.profile_page.get_last_name() == last_name
            assert self.profile_page.get_phone() == phone