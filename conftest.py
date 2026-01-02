import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.options import Options
import os
from datetime import datetime
import glob

def find_chromedriver_executable():
    """Find the actual chromedriver executable, handling Mac ARM64 nested structure"""
    try:
        # First, try webdriver-manager's install method
        driver_path = ChromeDriverManager().install()
        
        # Check if it's actually an executable file
        if os.path.isfile(driver_path) and os.access(driver_path, os.X_OK):
            return driver_path
        
        # If not, search for chromedriver in the wdm directory
        wdm_base = os.path.expanduser("~/.wdm/drivers/chromedriver")
        if os.path.exists(wdm_base):
            # Search recursively for chromedriver executable
            pattern = os.path.join(wdm_base, "**/chromedriver")
            matches = glob.glob(pattern, recursive=True)
            for match in matches:
                if os.path.isfile(match) and os.access(match, os.X_OK):
                    # Make sure it's not a directory or text file
                    if not match.endswith(".txt") and not os.path.isdir(match):
                        return match
        
        # Fallback: return the path webdriver-manager gave us
        return driver_path
    except Exception as e:
        print(f"Error finding chromedriver: {e}")
        return None

@pytest.fixture(scope="function")
def driver():
    """Setup and teardown Chrome driver for each test"""
    # Setup Chrome options
    chrome_options = Options()
    # chrome_options.add_argument("--headless")  # Uncomment to run in background
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Find and use ChromeDriver
    driver_path = find_chromedriver_executable()
    
    if driver_path and os.path.exists(driver_path):
        service = Service(driver_path)
        driver = webdriver.Chrome(service=service, options=chrome_options)
    else:
        # Fallback: let webdriver-manager handle it
        try:
            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=chrome_options)
        except:
            # Last resort: use system chromedriver if in PATH
            driver = webdriver.Chrome(options=chrome_options)
    
    driver.maximize_window()
    driver.implicitly_wait(10)  # Wait up to 10 seconds for elements
    
    yield driver
    
    # Teardown - close browser
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Hook to capture test results and take screenshots on failure"""
    outcome = yield
    rep = outcome.get_result()
    
    # Take screenshot on failure
    if rep.when == "call" and rep.failed:
        # Get driver from test item
        if hasattr(item, "funcargs") and "driver" in item.funcargs:
            driver = item.funcargs["driver"]
            
            # Create screenshots directory
            screenshot_dir = "screenshots"
            os.makedirs(screenshot_dir, exist_ok=True)
            
            # Take screenshot
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = f"{screenshot_dir}/failure_{item.name}_{timestamp}.png"
            driver.save_screenshot(screenshot_path)
            print(f"\nScreenshot saved: {screenshot_path}")
