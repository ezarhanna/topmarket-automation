from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):
    ACCOUNT_BTN = (By.CSS_SELECTOR, "#sw_dropdown_147 .ut2-icon-outline-account-circle")
    REGISTER_BTN = (By.CSS_SELECTOR, ".ty-account-info__buttons.buttons-container .ty-btn.ty-btn__primary")
    PHONE = (By.CSS_SELECTOR, "#elm_9")
    EMAIL = (By.CSS_SELECTOR, "#email")
    PASSWORD = (By.CSS_SELECTOR, "#password1")
    CONFIRM_PASSWORD = (By.CSS_SELECTOR, "#password2")
    AGREE_BTN = (By.CSS_SELECTOR, ".ty-gdpr-agreement--text")
    SUBMIT_BTN = (By.CSS_SELECTOR, ".ty-profile-field__buttons button[type='submit']")
    ERROR_MSG = (By.CSS_SELECTOR, ".ty-error-text")  # check the real class in DevTools
    SUCCESS_MSG = (By.CSS_SELECTOR, ".cm-notification-content")

    #contact info
    PROFILE_NAME=(By.CSS_SELECTOR, "#elm_profile_id")
    SAVE_BTN=   (By.CSS_SELECTOR, "#save_profile_but")
    ##error
    EMAIL_ERROR = (By.CSS_SELECTOR, "#email_error_message")
    PASSWORD_ERROR = (By.CSS_SELECTOR, "#password1_error_message")
    CONFIRM_PASSWORD_ERROR = (By.CSS_SELECTOR, "#password2_error_message")

    def open_register_form(self):
        self.click(self.ACCOUNT_BTN)
        self.click(self.REGISTER_BTN)

    def fill_form(self, phone, email, password, confirm_password, agree=True):
        self.fill_text(self.PHONE, phone)
        self.fill_text(self.EMAIL, email)
        self.fill_text(self.PASSWORD, password)
        self.fill_text(self.CONFIRM_PASSWORD, confirm_password)
        if agree:
            self.click(self.AGREE_BTN)

    def submit(self):
        self.click(self.SUBMIT_BTN)

    def register(self, phone, email, password, confirm_password, agree=True):
        self.open_register_form()
        self.fill_form(phone, email, password, confirm_password, agree)
        self.submit()

    def get_error_message(self):
        return self.get_text(self.ERROR_MSG)


    def is_registered(self):
        return self.is_displayed(self.SUCCESS_MSG)

    def contact_info(self,profile_name):
        self.fill_text(self.PROFILE_NAME, profile_name)
        self.fill_text(self.EMAIL, profile_name)

    def save_prof(self):
        self.click(self.SAVE_BTN)



    def is_field_error_displayed(self, field):
        errors = {
            "email": self.EMAIL_ERROR,
            "password": self.PASSWORD_ERROR,
            "confirm": self.CONFIRM_PASSWORD_ERROR,
        }
        return self.is_displayed(errors[field])

