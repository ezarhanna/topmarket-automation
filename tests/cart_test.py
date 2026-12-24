import allure
import pytest
import time

from tests.base_test import BaseTest


class Test_Cart(BaseTest):

    @allure.title("Add first product from All Computers to the cart")
    @allure.description("Open Computers, choose the first product, add it to the cart and verify the cart count increased by 1")
    def test_01_add_first_product_to_cart(self):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step("Choose first product"):
            product_name = self.cart_page.choose_first_product()
        with allure.step("Get cart count before"):
            count_before = self.cart_page.get_cart_count()
        with allure.step(f"Add '{product_name}' to cart"):
            self.cart_page.add_to_cart()
        with allure.step("Verify cart count increased by 1"):
            self.cart_page.wait.until(lambda d: self.cart_page.get_cart_count() == count_before + 1)
            assert self.cart_page.get_cart_count() == count_before + 1, \
                f"Cart count is not {count_before + 1}"

    @allure.title("Add first product from a subcategory to the cart")
    @allure.description("Open Computers > subcategory, choose the first product, add it to the cart and verify the cart count increased by 1")
    @pytest.mark.parametrize("subcategory", ["Monitors", "Laptops", "Desktops"])
    def test_02_add_product_from_subcategory(self, subcategory):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step(f"Choose subcategory '{subcategory}'"):
            self.cart_page.choose_subcategory(subcategory)
        with allure.step("Choose first product"):
            product_name = self.cart_page.choose_first_product()
        with allure.step("Get cart count before"):
            count_before = self.cart_page.get_cart_count()
        with allure.step(f"Add '{product_name}' to cart"):
            self.cart_page.add_to_cart()
        with allure.step("Verify cart count increased by 1"):
            self.cart_page.wait.until(lambda d: self.cart_page.get_cart_count() == count_before + 1)
            assert self.cart_page.get_cart_count() == count_before + 1, \
                f"Cart count is not {count_before + 1}"

    @allure.title("Clear cart")
    @allure.description("Add a product to the cart, clear the cart and verify it is empty")
    def test_03_clear_cart(self):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step("Choose first product"):
            product_name = self.cart_page.choose_first_product()
        with allure.step("Get cart count before"):
            count_before = self.cart_page.get_cart_count()
        with allure.step(f"Add '{product_name}' to cart"):
            self.cart_page.add_to_cart()
        with allure.step("Close 'added to cart' popup"):
            self.cart_page.close_adds()
        with allure.step("Verify cart count increased by 1"):
            self.cart_page.wait.until(lambda d: self.cart_page.get_cart_count() == count_before + 1)
        with allure.step("Open cart and clear it"):
            self.cart_page.view_clear_cart()
        with allure.step("Verify cart is empty"):
            message = self.cart_page.get_empty_cart()
            assert "Your cart is empty" in message, f"Expected 'Your cart is empty' but got '{message}'"

    @allure.title("Subcategory product count matches")
    @allure.description("The number shown next to a subcategory equals the number of products inside it")
    @pytest.mark.parametrize("subcategory", ["AI Computers", "All-In-One Computers", "Software"])
    def test_04_subcategory_count_matches(self, subcategory):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step(f"Read the count shown for '{subcategory}'"):
            expected = self.cart_page.get_subcategory_count(subcategory)
        with allure.step(f"Open '{subcategory}'"):
            self.cart_page.choose_subcategory(subcategory)
        with allure.step("Count products on the page"):
            actual = self.cart_page.get_products_on_page_count()
        with allure.step(f"Verify {actual} == {expected}"):
            assert actual == expected, f"Tile shows {expected} but page has {actual} products"

    @allure.title("Sort subcategory by price and add the cheapest product")
    @allure.description(
        "Open a subcategory, sort by price low to high, verify the sort, add the first (cheapest) product to the cart, then clear the cart")
    @pytest.mark.parametrize("subcategory", ["AI Computers", "All-In-One Computers", "Software"])
    def test_05_sort_and_add_cheapest(self, subcategory):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step(f"Open subcategory '{subcategory}'"):
            self.cart_page.choose_subcategory(subcategory)
        with allure.step("Sort by 'Price: Low to High'"):
            self.cart_page.choose_sort("Price: Low to High")
        with allure.step("Verify prices are sorted low to high"):
            prices = self.cart_page.get_prices()
            assert prices == sorted(prices), f"Prices not sorted: {prices}"
        with allure.step("Choose first (cheapest) product"):
            product_name = self.cart_page.choose_first_product()
        with allure.step("Get cart count before"):
            count_before = self.cart_page.get_cart_count()
        with allure.step(f"Add '{product_name}' to cart"):
            self.cart_page.add_to_cart()
        with allure.step("Close 'added to cart' popup"):
            self.cart_page.close_adds()
        with allure.step("Verify cart count increased by 1"):
            self.cart_page.wait.until(lambda d: self.cart_page.get_cart_count() == count_before + 1)
        with allure.step("Open cart and clear it"):
            self.cart_page.view_clear_cart()
        with allure.step("Verify cart is empty"):
            message = self.cart_page.get_empty_cart()
            assert "Your cart is empty" in message, f"Expected 'Your cart is empty' but got '{message}'"


    @allure.title("Sort products by name")
    @pytest.mark.parametrize("option, descending", [
        ("from A to Z", False),
        ("from Z to A", True),
    ])
    def test_06_sort_by_name(self, option, descending):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step(f"Sort by '{option}'"):
            self.cart_page.choose_sort(option)
        with allure.step("Read product names"):
            names = self.cart_page.get_product_names()
        with allure.step("Verify names are sorted"):
            assert names == sorted(names, key=str.lower, reverse=descending), f"Names not sorted: {names}"

    @allure.title("Sort products by popular items first")
    @pytest.mark.parametrize("option", [
        "Popular First"
        ])
    def test_07_sort_by_popularity(self ,option):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step(f"Sort by '{option}'"):
            self.cart_page.choose_sort(option)
        with allure.step("Read product names"):
            names = self.cart_page.get_product_names()
        with allure.step("Verify names are sorted"):
            assert option in self.cart_page.get_current_sort(), \
                f"Expected sort '{option}' but got '{self.cart_page.get_current_sort()}'"

    @allure.title("Filter products by price range")
    @allure.description("Open Computers, set a price range and verify all prices are inside it")
    def test_08_filter_by_price(self):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step("Set price range 10000 - 20000"):
            self.cart_page.choose_price_range(10000, 20000)
        with allure.step("Verify all prices are in range"):
            prices = self.cart_page.get_prices()
            assert prices, "No products found"
            for p in prices:
                assert 10000 <= p <= 20000, f"Price {p} is outside 10000-20000"

    @allure.title("Compare two products and choose the one with more features")
    @allure.description(
        "Add two products to compare, open the comparison page, count each product's features and choose the one with more")
    def test_09_compare_products(self):
        with allure.step("Open Computers category"):
            self.menu_page.choose_category("Computers")
        with allure.step("Get compare count before"):
            count_before = self.cart_page.get_compare_count()
        with allure.step("Choose first product"):
            first_product = self.cart_page.choose_first_product()
        with allure.step(f"Add '{first_product}' to comparison"):
            self.cart_page.add_to_comparison()
        with allure.step("Close compare popup"):
            self.cart_page.close_compare_adds()
        with allure.step("Go back to the category"):
            self.driver.back()
        with allure.step("Choose second product"):
            second_product = self.cart_page.choose_product_by_index(1)
        with allure.step(f"Add '{second_product}' to comparison"):
            self.cart_page.add_to_comparison()
        with allure.step("Close compare popup"):
            self.cart_page.close_compare_adds()
        with allure.step("Verify compare count increased by 2"):
            self.cart_page.wait.until(lambda d: self.cart_page.get_compare_count() == count_before + 2)
        with allure.step("Open comparison page"):
            self.cart_page.open_compare_page()
        with allure.step("Read features of both products"):
            features_1 = self.cart_page.get_product_features(0)
            features_2 = self.cart_page.get_product_features(1)
        with allure.step("Choose the product that has more features"):
            winner = self.cart_page.compare_2_products(features_1, features_2)
            allure.attach(f"{first_product}: {len(features_1)} features\n"
                          f"{second_product}: {len(features_2)} features\n"
                          f"Winner: product {winner}",
                          name="Comparison result", attachment_type=allure.attachment_type.TEXT)
        with allure.step("Verify both products have features"):
            assert features_1 and features_2, "Comparison table is empty"








