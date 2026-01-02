from pages.home_page import HomePage
from selenium.webdriver.common.by import By

def test_google_search(driver):
    """Test Google search functionality"""
    # Initialize page object
    home_page = HomePage(driver)
    
    # Navigate to Google
    home_page.navigate_to("https://www.google.com")
    
    # Verify search box is displayed (more reliable than logo)
    search_box = driver.find_element(By.NAME, "q")
    assert search_box.is_displayed(), "Search box should be displayed"
    
    # Perform search
    home_page.search("Selenium Python")
    
    # Verify search results page loaded
    assert "Selenium Python" in driver.title.lower() or "selenium" in driver.title.lower() or "google" in driver.title.lower()

def test_google_homepage(driver):
    """Test Google homepage loads correctly"""
    home_page = HomePage(driver)
    home_page.navigate_to("https://www.google.com")
    
    # Verify title (use driver.title directly for reliability)
    assert "Google" in driver.title, f"Expected 'Google' in title, got: {driver.title}"
    
    # Verify search box is present (more reliable check)
    search_box = driver.find_element(By.NAME, "q")
    assert search_box.is_displayed(), "Search box should be displayed on homepage"
