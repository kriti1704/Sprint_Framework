"""Page object for the application login screen."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage

class LoginPage(BasePage):
    """Encapsulates login page actions and locators."""

    LOGIN = (By.XPATH, "//a[contains(normalize-space(.), 'Login') and @href='/notes/app/login']")
    EMAIL_INPUT = (By.ID, "email")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(normalize-space(.), 'Login')]")

    def __init__(self, driver):
        super().__init__(driver)

    def click_login_link(self):
        self.scroll_to_element(self.LOGIN)
        self.click_element(self.LOGIN)
        
    def enter_email(self, email):
        self.scroll_to_element(self.EMAIL_INPUT)
        self.enter_text(self.EMAIL_INPUT, email)

    def enter_password(self, password):
        self.scroll_to_element(self.PASSWORD_INPUT)
        self.enter_text(self.PASSWORD_INPUT, password)

    def click_login_button(self):
        self.scroll_to_element(self.LOGIN_BUTTON)
        self.click_element(self.LOGIN_BUTTON)
        
        


  