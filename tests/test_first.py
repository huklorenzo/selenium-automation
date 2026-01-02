from selenium.webdriver.common.by import By

def test_open_google(driver):
    """Test opening Google homepage"""
    # Navigate to website
    driver.get("https://www.google.com")
    
    # Verify page title
    assert "Google" in driver.title
    
    # Find search box
    search_box = driver.find_element(By.NAME, "q")
    assert search_box.is_displayed()
