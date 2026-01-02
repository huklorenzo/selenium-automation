from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # Locators
        self.inventory_list = (By.CLASS_NAME, "inventory_list")
        self.product_items = (By.CLASS_NAME, "inventory_item")
        self.add_to_cart_button = (By.CSS_SELECTOR, "button.btn_inventory")
        self.cart_icon = (By.CLASS_NAME, "shopping_cart_link")
    
    def is_inventory_displayed(self):
        """Check if inventory page is loaded"""
        try:
            inventory = self.wait.until(
                EC.presence_of_element_located(self.inventory_list)
            )
            return inventory.is_displayed()
        except:
            return False
    
    def get_product_count(self):
        """Get number of products"""
        products = self.driver.find_elements(*self.product_items)
        return len(products)
    
    def add_product_to_cart(self, product_name):
        """Add a specific product to cart"""
        products = self.driver.find_elements(*self.product_items)
        for product in products:
            if product_name in product.text:
                add_button = product.find_element(*self.add_to_cart_button)
                add_button.click()
                return True
        return False
    
    def click_cart(self):
        """Click cart icon"""
        cart = self.wait.until(
            EC.element_to_be_clickable(self.cart_icon)
        )
        cart.click()
