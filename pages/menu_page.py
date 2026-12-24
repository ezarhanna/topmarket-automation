from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage


class MenuPage(BasePage):
    MENU_LINKS = (By.CSS_SELECTOR, ".ut2-menu__list > .ut2-menu__item > a.ut2-menu__link")

    def choose_category(self, category_name):
        items = self.wait.until(EC.visibility_of_all_elements_located(self.MENU_LINKS))
        for item in items:
            if item.text.strip() == category_name:
                item.click()
                return
        raise AssertionError(f"Category '{category_name}' not found in menu")

    def choose_subcategory(self, category, subcategory):
        main = (By.XPATH, f"//a[contains(@class,'ut2-menu__link') and normalize-space()='{category}']")
        sub = (By.XPATH, f"//a[contains(@class,'ut2-menu__link') and normalize-space()='{category}']"
                         f"/following-sibling::div[contains(@class,'ut2-menu__submenu')]//a[normalize-space()='{subcategory}']")
        self.hover(main)
        self.click(sub)

    def get_category_names(self):
        items = self.wait.until(EC.visibility_of_all_elements_located(self.MENU_LINKS))
        return [item.text.strip() for item in items]