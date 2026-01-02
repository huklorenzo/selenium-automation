from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_valid_login(driver):
    """Test login with valid credentials"""
    login_page = LoginPage(driver)
    inventory_page = InventoryPage(driver)
    
    # Navigate to login page
    login_page.navigate_to()
    
    # Login with valid credentials
    login_page.login("standard_user", "secret_sauce")
    
    # Verify successful login - inventory page should be displayed
    assert inventory_page.is_inventory_displayed(), "Login should be successful"
    assert "inventory" in driver.current_url.lower()

def test_invalid_login(driver):
    """Test login with invalid credentials"""
    login_page = LoginPage(driver)
    
    # Navigate to login page
    login_page.navigate_to()
    
    # Try to login with invalid credentials
    login_page.login("invalid_user", "wrong_password")
    
    # Verify error message is displayed
    assert login_page.is_error_displayed(), "Error message should be displayed"
    
    error_msg = login_page.get_error_message()
    assert "username and password do not match" in error_msg.lower()

def test_empty_credentials(driver):
    """Test login with empty credentials"""
    login_page = LoginPage(driver)
    
    # Navigate to login page
    login_page.navigate_to()
    
    # Try to login with empty fields
    login_page.click_login()
    
    # Verify error message
    assert login_page.is_error_displayed(), "Error should be displayed for empty fields"

def test_locked_user(driver):
    """Test login with locked user account"""
    login_page = LoginPage(driver)
    
    # Navigate to login page
    login_page.navigate_to()
    
    # Try to login with locked user
    login_page.login("locked_out_user", "secret_sauce")
    
    # Verify error message
    assert login_page.is_error_displayed(), "Error should be displayed for locked user"
    error_msg = login_page.get_error_message()
    assert "locked" in error_msg.lower()
