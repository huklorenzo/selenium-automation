from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # Locators
        self.search_box = (By.NAME, "q")
        self.search_button = (By.NAME, "btnK")
        self.google_logo = (By.ID, "hplogo")
    
    def navigate_to(self, url):
        """Navigate to a URL"""
        self.driver.get(url)
    
    def search(self, query):
        """Perform a search"""
        search_input = self.wait.until(
            EC.presence_of_element_located(self.search_box)
        )
        search_input.clear()
        search_input.send_keys(query)
        
        # Click search button
        search_btn = self.wait.until(
            EC.element_to_be_clickable(self.search_button)
        )
        search_btn.click()
    
    def get_title(self):
        """Get page title"""
        return self.driver.title
    
    def is_logo_displayed(self):
        """Check if Google logo is displayed"""
        try:
            logo = self.driver.find_element(*self.google_logo)
            return logo.is_displayed()
        except:
            return False
