from selenium.webdriver.common.by import By
from pages.base_page import BasePage

from selenium.webdriver.support import expected_conditions as EC

class SignInPage(BasePage):
    ACCOUNT_BTN = (By.CSS_SELECTOR, "#sw_dropdown_147 .ut2-icon-outline-account-circle")
    SIGN_IN_LINK = (By.CSS_SELECTOR, "a[data-ca-target-id='login_block2394']")
    ###########
    EMAIL = (By.CSS_SELECTOR, "#login_popup2394")
    PASSWORD = (By.CSS_SELECTOR, "#psw_popup2394")
    SIGN_IN_BTN = (By.CSS_SELECTOR, ".ty-btn__login.ty-btn__secondary.ty-btn")
    ############
    SIGN_OUT_LINK = (By.CSS_SELECTOR, ".ty-account-info__buttons.buttons-container > .ty-btn.ty-btn__primary")
    ##errors
    EMAIL_ERROR = (By.CSS_SELECTOR, "#login_popup2394_error_message")
    PASSWORD_ERROR = (By.CSS_SELECTOR, "#psw_popup2394_error_message")
    ERROR_MSG = (By.CSS_SELECTOR, ".ty-login-form__wrong-credentials-text")

    def open_sign_in_form(self):
        self.click(self.ACCOUNT_BTN)
        self.click(self.SIGN_IN_LINK)


    def sign_in(self, email, password):
        self.fill_text(self.EMAIL, email)
        self.fill_text(self.PASSWORD, password)
        self.click(self.SIGN_IN_BTN)

    def sign_out(self):
        self.click(self.ACCOUNT_BTN)
        self.click(self.SIGN_OUT_LINK)

    def is_signed_in(self):
        self.wait.until(EC.invisibility_of_element_located(self.EMAIL))  # popup closed
        self.click(self.ACCOUNT_BTN)
        return self.is_displayed(self.SIGN_OUT_LINK)

    def is_error_displayed(self):
        return self.is_displayed(self.ERROR_MSG)



    def is_email_error_displayed(self):
        return self.is_displayed(self.EMAIL_ERROR)

    def is_password_error_displayed(self):
        return self.is_displayed(self.PASSWORD_ERROR)

