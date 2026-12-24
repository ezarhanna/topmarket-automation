
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
import re
import random

from selenium.webdriver.common.keys import Keys


class CartPage(BasePage):
    PRODUCT_NAMES = (By.CSS_SELECTOR, "a.product-title")
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "button.ty-btn__add-to-cart")
    CART_COUNT = (By.CSS_SELECTOR, ".ut2-icon-use_icon_cart.filled>.ty-minicart-count")
    CHOOSE_CAT = (By.CSS_SELECTOR, ".subcategories.clearfix .tm-sub-name")

    CART_BTN = (By.CSS_SELECTOR, ".ut2-icon-use_icon_cart.filled")
    VIEW_CART = (By.CSS_SELECTOR, ".cart_buttons > .ty-btn.ty-btn__outline")
    CLEAR_BTN = (By.CSS_SELECTOR, ".ty-btn.ty-btn__outline.text-button")
    CLOSE_ADDS = (By.CSS_SELECTOR, ".ty-btn.ty-btn__secondary.cm-notification-close")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, ".ty-no-items")
    SUB_CAT_TILES = (By.CSS_SELECTOR, ".subcategories.clearfix .ty-subcategories__item")
    ####
    SORT_DROPDOWN = (By.CSS_SELECTOR, "#sw_elm_sort_fields")
    DD_SORT_BY = (By.CSS_SELECTOR, "a.ty-sort-dropdown__content-item-a")
    PRODUCT_PRICES = (By.CSS_SELECTOR, ".ty-price .ty-price-num")
    ##proce range
    MIN_PRICE = (By.CSS_SELECTOR, "input[aria-label='Minimum price']")
    MAX_PRICE = (By.CSS_SELECTOR, "input[aria-label='Maximum price']")
    ##comparision
    COMPARE_BTN = (By.CSS_SELECTOR, ".ut2-add-to-compare.cm-ajax.cm-ajax-full-render.label>.ut2-icon-addchart_black_line")
    COMPARE_COUNT=(By.CSS_SELECTOR,".count")
    CLOSE_COMPARE_ADD=(By.CSS_SELECTOR,".cm-notification-close")
    OPEN_COMPARE_PAGE=(By.CSS_SELECTOR,"#abt__ut2_compared_products")
    FEATURE_ROWS = (By.CSS_SELECTOR, "tr.ty-compare-feature__row")
    CLOSE_COMPARISON_PAGE=(By.CSS_SELECTOR,".ty-btn.ty-btn__secondary.text-button ")


    def get_subcategory_names(self):
        items = self.wait.until(EC.visibility_of_all_elements_located(self.CHOOSE_CAT))
        return [item.text.strip() for item in items]

    def choose_subcategory(self, name):
        items = self.wait.until(EC.visibility_of_all_elements_located(self.CHOOSE_CAT))
        for item in items:
            if item.text.strip().startswith(name):
                item.click()
                return
        raise AssertionError(f"Subcategory '{name}' not found. Available: {self.get_subcategory_names()}")

    def choose_product(self, name):
        products = self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_NAMES))
        for p in products:
            if p.text.strip() == name:
                p.click()
                return
        raise AssertionError(f"Product '{name}' not found")

    def add_to_cart(self):
        buttons = self.wait.until(EC.presence_of_all_elements_located(self.ADD_TO_CART_BTN))
        visible = [b for b in buttons if b.is_displayed()]
        assert visible, "No visible Buy button found"
        btn = visible[0]
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
        try:
            btn.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", btn)

    def close_adds(self):
        self.click(self.CLOSE_ADDS)

    def close_compare_adds(self):

        self.click(self.CLOSE_COMPARE_ADD)

    def close_cart(self):

        self.click(self.CLOSE_CART)
    def close_comparison_page(self):
        self.click(self.CLOSE_COMPARISON_PAGE)
    def get_empty_cart(self):
        return self.get_text(self.EMPTY_CART_MESSAGE)


    def get_cart_count(self):
        elements = self.driver.find_elements(*self.CART_COUNT)
        if not elements or not elements[0].text.strip():
            return 0
        return int(elements[0].text.strip())

    def get_compare_count(self):
        elements = self.driver.find_elements(*self.COMPARE_COUNT)
        if not elements or not elements[0].text.strip():
            return 0
        return int(elements[0].text.strip())

    def choose_first_product(self):
        products = self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_NAMES))
        name = products[0].text.strip()
        products[0].click()
        return name

    def choose_random_product(self):
        products = self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_NAMES))
        product = random.choice(products)
        name = product.text.strip()
        self.safe_click(product)
        return name

    def view_clear_cart(self):
        self.click(self.CART_BTN)
        self.click(self.VIEW_CART)
        self.click(self.CLEAR_BTN)
        try:
            self.wait.until(EC.alert_is_present()).accept()
        except Exception:
            pass

    def get_product_names(self):
        products = self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_NAMES))
        return [p.text.strip() for p in products]

    def get_subcategory_count(self, name):
        tiles = self.wait.until(EC.visibility_of_all_elements_located(self.SUB_CAT_TILES))
        for tile in tiles:
            text = tile.text.strip()  # e.g. "AI Computers (4)"
            if text.startswith(name):
                match = re.search(r"\((\d+)\)", text)
                assert match, f"No count found in '{text}'"
                return int(match.group(1))
        raise AssertionError(f"Subcategory '{name}' not found")

    def get_products_on_page_count(self):
        products = self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_NAMES))
        return len(products)

    def choose_sort(self, choice):
        self.click(self.SORT_DROPDOWN)
        self.wait.until(EC.visibility_of_any_elements_located(self.DD_SORT_BY))  # wait until at least one is visible
        options = [o for o in self.driver.find_elements(*self.DD_SORT_BY) if o.is_displayed()]
        for option in options:
            if option.text.strip() == choice:
                old_first_product = self.driver.find_element(*self.PRODUCT_NAMES)
                option.click()
                self.wait.until(EC.staleness_of(old_first_product))
                return
        raise AssertionError(f"Sort option '{choice}' not found. Available: {[o.text.strip() for o in options]}")


    def get_prices(self):
        elements = self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_PRICES))
        prices = []
        for el in elements:
            digits = "".join(c for c in el.text if c.isdigit())
            if digits:
                prices.append(int(digits))
        return prices

    def get_current_sort(self):
        return self.get_text(self.SORT_DROPDOWN)

    def set_price_field(self, locator, value):
        old_first_product = self.driver.find_element(*self.PRODUCT_NAMES)
        el = self.wait.until(EC.element_to_be_clickable(locator))
        el.click()
        el.send_keys(Keys.CONTROL, "a")
        el.send_keys(Keys.BACKSPACE)
        el.send_keys(str(value))
        el.send_keys(Keys.ENTER)
        try:
            self.wait.until(EC.staleness_of(old_first_product))
        except TimeoutException:
            pass

    def choose_price_range(self, min_price, max_price):
        self.set_price_field(self.MIN_PRICE, min_price)
        self.set_price_field(self.MAX_PRICE, max_price)
        self.wait.until(lambda d: self.get_prices() and
                                  all(min_price <= p <= max_price for p in self.get_prices()))

    def add_to_comparison(self):
        self.click(self.COMPARE_BTN)

    def open_compare_page(self):
        self.click(self.OPEN_COMPARE_PAGE)


    def choose_product_by_index(self, index):
        products = self.wait.until(EC.visibility_of_all_elements_located(self.PRODUCT_NAMES))
        name = products[index].text.strip()
        self.safe_click(products[index])
        return name
    def get_product_features(self, product_index):
        """product_index: 0 = first product, 1 = second"""
        rows = self.wait.until(EC.presence_of_all_elements_located(self.FEATURE_ROWS))
        features = []
        for row in rows:
            cells = row.find_elements(By.CSS_SELECTOR, "td.ty-compare-feature_item_size")
            if len(cells) > product_index:
                value = cells[product_index].get_attribute("textContent").strip()
                if value and value != "-":
                    features.append(value)
        return features

    def compare_2_products(self, features_prod1, features_prod2):
        if len(features_prod1) > len(features_prod2):
            return 1
        elif len(features_prod2) > len(features_prod1):
            return 2
        return 0  # same number of features



