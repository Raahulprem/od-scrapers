from selenium.webdriver.common.by import By
import time
from pages.base_page import BasePage

class LoginPage(BasePage):
    GOOGLE_LOGIN_BUTTON = (By.ID, "google_login_button")
    EMAIL_INPUT = (By.ID, "identifierId")
    PASSWORD_INPUT = (By.CSS_SELECTOR, 'input[type="password"]')
    CONTINUE_BUTTON = (By.XPATH, "//button[.//span[text()='Continue']]")

    def login(self, email, password):
        self.driver.get('https://slack.com/signin#/signin')
        self.click(self.GOOGLE_LOGIN_BUTTON)
        self.send_keys(self.EMAIL_INPUT, email)
        self.click((By.ID, "identifierNext"))
        
        time.sleep(5)
        self.send_keys(self.PASSWORD_INPUT, password)
        self.click((By.ID, "passwordNext"))
        
        time.sleep(5)
        self.click(self.CONTINUE_BUTTON)

        time.sleep(5)
        try:
            self.click((By.XPATH, "//a[text()='use Slack in your browser']"))
        except  Exception as e:
            print(f"Error: {e}")