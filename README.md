# Selenium Automation Project

## Overview
Complete web automation testing project using Selenium WebDriver with Python.

## Features
- Page Object Model (POM) design pattern
- Pytest framework
- Automated browser testing
- Screenshot capture on failures
- HTML test reports

## Test Coverage
- Google search functionality
- Sauce Demo login tests
- E-commerce product interactions
- Error handling and validation

## Setup

### Prerequisites
- Python 3.8+
- Chrome browser

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run tests:
```bash
pytest tests/ -v
```

3. Generate HTML report:
```bash
pytest tests/ --html=report.html --self-contained-html
```

## Project Structure
```
selenium-automation/
├── tests/          # Test files
│   ├── test_first.py
│   ├── test_search.py
│   ├── test_login.py
│   └── test_ecommerce.py
├── pages/          # Page Object classes
│   ├── home_page.py
│   ├── login_page.py
│   └── inventory_page.py
├── screenshots/    # Failure screenshots (auto-created)
├── conftest.py     # Pytest configuration
├── requirements.txt
└── README.md
```

## Running Tests

### Run all tests:
```bash
pytest tests/ -v
```

### Run specific test file:
```bash
pytest tests/test_login.py -v
```

### Run specific test:
```bash
pytest tests/test_login.py::test_valid_login -v
```

### Run with HTML report:
```bash
pytest tests/ --html=report.html --self-contained-html -v
```

## Test Scenarios

### Google Tests
- `test_open_google`: Verify Google homepage loads
- `test_google_search`: Test search functionality
- `test_google_homepage`: Verify homepage elements

### Login Tests
- `test_valid_login`: Login with valid credentials
- `test_invalid_login`: Login with invalid credentials
- `test_empty_credentials`: Login with empty fields
- `test_locked_user`: Login with locked account

### E-commerce Tests
- `test_add_product_to_cart`: Add product to shopping cart
- `test_view_products`: Verify products are displayed
- `test_navigate_to_cart`: Navigate to cart page

## Technologies
- **Selenium WebDriver**: Browser automation
- **Python**: Programming language
- **Pytest**: Testing framework
- **WebDriver Manager**: Automatic driver management

## Page Object Model

This project uses the Page Object Model (POM) design pattern:
- Each page has its own class
- Locators are defined in page classes
- Reusable methods for page interactions
- Easy maintenance and updates

## Screenshots

Screenshots are automatically captured on test failures and saved in the `screenshots/` directory.

## Reports

HTML test reports are generated using pytest-html. Open `report.html` in a browser to view detailed test results.

## Notes

- Tests use Sauce Demo website (https://www.saucedemo.com/) for e-commerce testing
- Google tests use Google homepage
- All tests are configured to run in Chrome browser
- Headless mode can be enabled in `conftest.py`
