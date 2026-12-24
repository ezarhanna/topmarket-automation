from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProfilePage(BasePage):
    ACCOUNT_BTN = (By.CSS_SELECTOR, "#sw_dropdown_147 .ut2-icon-outline-account-circle")
    PROFILE_LINK = (By.CSS_SELECTOR, "#dropdown_147 > ul > li:nth-child(2) > a")
    FIRST_NAME = (By.CSS_SELECTOR, "#elm_14")
    LAST_NAME = (By.CSS_SELECTOR, "#elm_16")
    PHONE = (By.CSS_SELECTOR, "#elm_30")
    SAVE_BTN = (By.CSS_SELECTOR, "#save_profile_but")
    SUCCESS_MSG = (By.CSS_SELECTOR, ".alert-success")

    def open_profile(self):
        if not self.driver.find_element(*self.PROFILE_LINK).is_displayed():
            self.click(self.ACCOUNT_BTN)
        self.click(self.PROFILE_LINK)
    def update_field(self, locator, value):
        self.fill_text(locator, value)
        self.click(self.SAVE_BTN)

    def update_full_name(self, first_name, last_name, phone="1234567893"):
        self.fill_text(self.FIRST_NAME, first_name)
        self.fill_text(self.LAST_NAME, last_name)
        self.fill_text(self.PHONE, phone)
        self.click(self.SAVE_BTN)

    def get_first_name(self):
        return self.driver.find_element(*self.FIRST_NAME).get_attribute("value")

    def get_last_name(self):
        return self.driver.find_element(*self.LAST_NAME).get_attribute("value")

    def get_phone(self):
        return self.driver.find_element(*self.PHONE).get_attribute("value")
    def is_saved(self):
        return self.is_displayed(self.SUCCESS_MSG)