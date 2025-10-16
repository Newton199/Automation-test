"""
Q6. Pytest Test Function with Selenium (15 points)

This module demonstrates:
- Selenium WebDriver with Pytest
- Pytest fixtures for browser automation
- Test assertions with Selenium
- Explicit waits and element locators
- Clear test naming conventions
- Parametrized tests with Selenium
"""

import pytest
from typing import Tuple
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


# Configuration
LOGIN_URL = "https://example.com/login"
DASHBOARD_URL = "/dashboard"


class SeleniumLoginHelper:
    """Helper class for Selenium login operations"""
    
    @staticmethod
    def perform_login(driver, email: str, password: str, timeout: int = 10):
        """
        Perform login using Selenium WebDriver
        
        Args:
            driver: Selenium WebDriver instance
            email: User email
            password: User password
            timeout: Wait timeout in seconds
            
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            driver.get(LOGIN_URL)
            wait = WebDriverWait(driver, timeout)
            
            # Enter email
            email_field = wait.until(EC.presence_of_element_located((By.ID, "email")))
            email_field.clear()
            email_field.send_keys(email)
            
            # Enter password
            password_field = driver.find_element(By.ID, "password")
            password_field.clear()
            password_field.send_keys(password)
            
            # Click login button
            login_button = driver.find_element(By.ID, "login")
            login_button.click()
            
            # Wait for navigation
            wait.until(EC.url_contains(DASHBOARD_URL))
            return DASHBOARD_URL in driver.current_url
            
        except TimeoutException:
            return False
        except Exception:
            return False


# Pytest Fixtures
@pytest.fixture
def valid_credentials() -> Tuple[str, str]:
    """Fixture providing valid login credentials"""
    return ("user@test.com", "pass123")


@pytest.fixture
def invalid_credentials() -> Tuple[str, str]:
    """Fixture providing invalid login credentials"""
    return ("user@test.com", "wrongpass")


@pytest.fixture
def empty_credentials() -> Tuple[str, str]:
    """Fixture providing empty login credentials"""
    return ("", "")


@pytest.fixture
def setup_teardown():
    """Fixture for setup and teardown operations"""
    # Setup
    print("\nSetting up test environment...")
    yield
    # Teardown
    print("\nCleaning up test environment...")


@pytest.fixture(scope="function")
def browser():
    """Fixture for Selenium WebDriver with proper setup and teardown"""
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--start-maximized')
    
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    
    print("\n[Setup] Browser initialized")
    yield driver
    
    print("\n[Teardown] Closing browser")
    driver.quit()


# Selenium-Based Test Cases

def test_valid_login(browser):
    """Test successful login with valid credentials using Selenium"""
    result = SeleniumLoginHelper.perform_login(browser, "user@test.com", "pass123")
    assert result is True, "Login should succeed with valid credentials"


def test_valid_login_with_fixture(browser, valid_credentials):
    """Test successful login using fixture"""
    email, password = valid_credentials
    result = SeleniumLoginHelper.perform_login(browser, email, password)
    assert result is True, f"Login should succeed for {email}"


def test_invalid_login(browser):
    """Test login failure with invalid password"""
    browser.get(LOGIN_URL)
    
    # Enter credentials
    email_field = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.ID, "email"))
    )
    email_field.send_keys("user@test.com")
    
    password_field = browser.find_element(By.ID, "password")
    password_field.send_keys("wrongpass")
    
    login_button = browser.find_element(By.ID, "login")
    login_button.click()
    
    # Should NOT navigate to dashboard
    try:
        WebDriverWait(browser, 3).until(EC.url_contains(DASHBOARD_URL))
        assert False, "Should not navigate to dashboard with wrong password"
    except TimeoutException:
        assert True  # Expected behavior


def test_invalid_login_with_fixture(browser, invalid_credentials):
    """Test login failure using fixture"""
    email, password = invalid_credentials
    result = SeleniumLoginHelper.perform_login(browser, email, password)
    assert result is False, f"Login should fail for invalid credentials"


def test_empty_login(browser):
    """Test login failure with empty credentials"""
    browser.get(LOGIN_URL)
    
    # Click login without entering anything
    login_button = WebDriverWait(browser, 10).until(
        EC.element_to_be_clickable((By.ID, "login"))
    )
    login_button.click()
    
    # Should remain on login page
    assert LOGIN_URL in browser.current_url or "login" in browser.current_url


def test_empty_email(browser):
    """Test login failure with empty email"""
    browser.get(LOGIN_URL)
    
    # Only enter password
    password_field = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.ID, "password"))
    )
    password_field.send_keys("password123")
    
    login_button = browser.find_element(By.ID, "login")
    login_button.click()
    
    # Should show validation or stay on login page
    assert "login" in browser.current_url


def test_empty_password(browser):
    """Test login failure with empty password"""
    browser.get(LOGIN_URL)
    
    # Only enter email
    email_field = WebDriverWait(browser, 10).until(
        EC.presence_of_element_located((By.ID, "email"))
    )
    email_field.send_keys("user@test.com")
    
    login_button = browser.find_element(By.ID, "login")
    login_button.click()
    
    # Should show validation or stay on login page
    assert "login" in browser.current_url


def test_nonexistent_user(browser):
    """Test login failure with non-existent user"""
    result = SeleniumLoginHelper.perform_login(browser, "nonexistent@test.com", "anypassword")
    assert result is False, "Login should fail for non-existent user"


def test_case_sensitive_email(browser):
    """Test that email is case-sensitive"""
    result = SeleniumLoginHelper.perform_login(browser, "USER@TEST.COM", "pass123")
    assert result is False, "Email should be case-sensitive"


def test_multiple_valid_users(browser):
    """Test login with multiple valid user accounts"""
    valid_users = [
        ("user@test.com", "pass123"),
        ("admin@test.com", "admin123"),
        ("test@pagodalabs.com", "password123")
    ]
    
    for email, password in valid_users:
        result = SeleniumLoginHelper.perform_login(browser, email, password)
        assert result is True, f"Login should succeed for {email}"


# Parametrized Tests (Bonus)
@pytest.mark.parametrize("email,password,expected", [
    ("user@test.com", "pass123", True),
    ("admin@test.com", "admin123", True),
    ("test@pagodalabs.com", "password123", True),
    ("user@test.com", "wrongpass", False),
    ("invalid@test.com", "pass123", False),
])
def test_login_parametrized(browser, email, password, expected):
    """Parametrized test for various login scenarios using Selenium"""
    result = SeleniumLoginHelper.perform_login(browser, email, password)
    assert result == expected, f"Login({email}, {password}) should return {expected}"


# Test with setup and teardown
def test_login_with_setup_teardown(browser, setup_teardown, valid_credentials):
    """Test login with setup and teardown operations"""
    email, password = valid_credentials
    result = SeleniumLoginHelper.perform_login(browser, email, password)
    assert result is True, "Login should succeed with valid credentials"


# Test class grouping (Bonus)
class TestLoginValidation:
    """Group related login validation tests using Selenium"""
    
    def test_sql_injection_attempt(self, browser):
        """Test that SQL injection attempts are handled safely"""
        result = SeleniumLoginHelper.perform_login(browser, "admin' OR '1'='1", "password")
        assert result is False, "SQL injection attempt should fail"
    
    def test_special_characters_in_password(self, browser):
        """Test login with special characters"""
        result = SeleniumLoginHelper.perform_login(browser, "user@test.com", "p@ss!23#")
        assert result is False, "Should fail for non-matching password"
    
    def test_whitespace_handling(self, browser):
        """Test that whitespace is not trimmed"""
        result = SeleniumLoginHelper.perform_login(browser, " user@test.com ", "pass123")
        assert result is False, "Whitespace should not be automatically trimmed"


# Custom markers (Bonus)
@pytest.mark.smoke
def test_basic_login_smoke(browser):
    """Smoke test for basic login functionality"""
    result = SeleniumLoginHelper.perform_login(browser, "user@test.com", "pass123")
    assert result is True


@pytest.mark.regression
def test_login_regression(browser):
    """Regression test for login functionality"""
    # Test multiple scenarios
    assert SeleniumLoginHelper.perform_login(browser, "user@test.com", "pass123") is True
    assert SeleniumLoginHelper.perform_login(browser, "user@test.com", "wrongpass") is False


if __name__ == "__main__":
    # Run tests with pytest
    print("="*60)
    print("Running Selenium-based Pytest Login Tests")
    print("="*60)
    pytest.main([__file__, "-v", "--tb=short", "-s"])
