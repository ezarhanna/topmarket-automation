import allure
import pytest
from tests.base_test import BaseTest

class Test_Menu(BaseTest):



    @allure.title("Open main category from menu")
    @pytest.mark.parametrize("category", ["Computers", "Hardware", "Print & Scan"])
    def test_01_open_category(self, category):
        with allure.step(f"Choose '{category}' from menu"):
            self.menu_page.choose_category(category)
        with allure.step("Verify category page opened"):
            assert category.lower() in self.driver.title.lower()

    @allure.title("Open subcategory from menu")
    def test_02_open_subcategory(self):
        with allure.step("Hover Computers and choose Laptops"):
            self.menu_page.choose_subcategory("Computers", "Laptops")
        with allure.step("Verify subcategory page opened"):
            assert "laptops" in self.driver.title.lower()

