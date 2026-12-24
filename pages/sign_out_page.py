from selenium.webdriver.common.by import By
from pages.sign_in_page import SignInPage

class SignOutPage(SignInPage):
    PASSWORD_ERROR = (By.CSS_SELECTOR, "ty-login-form__wrong-credentials-text ty-error-text")
    ACCOUNT_BTN = (By.CSS_SELECTOR, "#sw_dropdown_147 .ut2-icon-outline-account-circle")
    SIGN_OUT_BTN = (By.CSS_SELECTOR, "a[href*='logout']")
    SIGN_IN_LINK = (By.CSS_SELECTOR, "a[data-ca-target-id='login_block2394']")

    def sign_out(self):
        visible = [l for l in self.driver.find_elements(*self.SIGN_OUT_BTN) if l.is_displayed()]
        if not visible:  # menu is closed, so open it
            self.click(self.ACCOUNT_BTN)
            visible = [l for l in self.wait.until(EC.presence_of_all_elements_located(self.SIGN_OUT_BTN))
                       if l.is_displayed()]
        self.safe_click(visible[0])

    def is_signed_out(self):
        self.click(self.ACCOUNT_BTN)
        return self.is_displayed(self.SIGN_IN_LINK)