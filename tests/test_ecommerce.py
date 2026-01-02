from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_add_product_to_cart(driver):
    """Test adding product to cart"""
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    # Login first
    login_page.navigate_to()
    login_page.login("standard_user", "secret_sauce")
    
    # Verify inventory page
    assert inventory_page.is_inventory_displayed()
    
    # Add product to cart
    product_added = inventory_page.add_product_to_cart("Sauce Labs Backpack")
    assert product_added, "Product should be added to cart"

def test_view_products(driver):
    """Test viewing products on inventory page"""
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    # Login
    login_page.navigate_to()
    login_page.login("standard_user", "secret_sauce")
    
    # Verify products are displayed
    assert inventory_page.is_inventory_displayed()
    
    # Verify product count
    product_count = inventory_page.get_product_count()
    assert product_count > 0, "Products should be displayed"
    assert product_count == 6, "Should have 6 products"

def test_navigate_to_cart(driver):
    """Test navigating to cart"""
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    # Login
    login_page.navigate_to()
    login_page.login("standard_user", "secret_sauce")
    
    # Click cart
    inventory_page.click_cart()
    
    # Verify cart page
    assert "cart" in driver.current_url.lower()
