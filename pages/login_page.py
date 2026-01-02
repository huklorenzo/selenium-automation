from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # Locators
        self.username_field = (By.ID, "user-name")
        self.password_field = (By.ID, "password")
        self.login_button = (By.ID, "login-button")
        self.error_message = (By.CSS_SELECTOR, "h3[data-test='error']")
    
    def navigate_to(self):
        """Navigate to login page"""
        self.driver.get("https://www.saucedemo.com/")
    
    def enter_username(self, username):
        """Enter username"""
        username_input = self.wait.until(
            EC.presence_of_element_located(self.username_field)
        )
        username_input.clear()
        username_input.send_keys(username)
    
    def enter_password(self, password):
        """Enter password"""
        password_input = self.driver.find_element(*self.password_field)
        password_input.clear()
        password_input.send_keys(password)
    
    def click_login(self):
        """Click login button"""
        login_btn = self.wait.until(
            EC.element_to_be_clickable(self.login_button)
        )
        login_btn.click()
    
    def login(self, username, password):
        """Complete login process"""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
    
    def get_error_message(self):
        """Get error message if login fails"""
        try:
            error = self.wait.until(
                EC.presence_of_element_located(self.error_message)
            )
            return error.text
        except:
            return None
    
    def is_error_displayed(self):
        """Check if error message is displayed"""
        try:
            error = self.driver.find_element(*self.error_message)
            return error.is_displayed()
        except:
            return False
