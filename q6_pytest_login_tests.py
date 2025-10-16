"""
Q6. Pytest Test Function (15 points)

This module demonstrates:
- Pytest test functions for login logic
- Test assertions
- Use of fixtures and setup functions
- Clear test naming conventions
"""

import pytest
from typing import Tuple


# Mock implementation of the login function for demonstration
# In a real scenario, this would be imported from app.auth
def login(email: str, password: str) -> bool:
    """
    Mock login function that validates credentials
    
    Args:
        email: User email
        password: User password
        
    Returns:
        bool: True if credentials are valid, False otherwise
    """
    # Mock valid credentials
    VALID_CREDENTIALS = {
        "user@test.com": "pass123",
        "admin@test.com": "admin123",
        "test@pagodalabs.com": "password123"
    }
    
    # Check for empty inputs
    if not email or not password:
        return False
    
    # Check if email exists and password matches
    if email in VALID_CREDENTIALS and VALID_CREDENTIALS[email] == password:
        return True
    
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


# Test Cases

def test_valid_login():
    """Test successful login with valid credentials"""
    result = login("user@test.com", "pass123")
    assert result is True, "Login should succeed with valid credentials"


def test_valid_login_with_fixture(valid_credentials):
    """Test successful login using fixture"""
    email, password = valid_credentials
    result = login(email, password)
    assert result is True, f"Login should succeed for {email}"


def test_invalid_login():
    """Test login failure with invalid password"""
    result = login("user@test.com", "wrongpass")
    assert result is False, "Login should fail with invalid password"


def test_invalid_login_with_fixture(invalid_credentials):
    """Test login failure using fixture"""
    email, password = invalid_credentials
    result = login(email, password)
    assert result is False, f"Login should fail for invalid credentials"


def test_empty_login():
    """Test login failure with empty credentials"""
    result = login("", "")
    assert result is False, "Login should fail with empty credentials"


def test_empty_email():
    """Test login failure with empty email"""
    result = login("", "password123")
    assert result is False, "Login should fail with empty email"


def test_empty_password():
    """Test login failure with empty password"""
    result = login("user@test.com", "")
    assert result is False, "Login should fail with empty password"


def test_nonexistent_user():
    """Test login failure with non-existent user"""
    result = login("nonexistent@test.com", "anypassword")
    assert result is False, "Login should fail for non-existent user"


def test_case_sensitive_email():
    """Test that email is case-sensitive"""
    result = login("USER@TEST.COM", "pass123")
    assert result is False, "Email should be case-sensitive"


def test_multiple_valid_users():
    """Test login with multiple valid user accounts"""
    valid_users = [
        ("user@test.com", "pass123"),
        ("admin@test.com", "admin123"),
        ("test@pagodalabs.com", "password123")
    ]
    
    for email, password in valid_users:
        result = login(email, password)
        assert result is True, f"Login should succeed for {email}"


# Parametrized Tests (Bonus)
@pytest.mark.parametrize("email,password,expected", [
    ("user@test.com", "pass123", True),
    ("admin@test.com", "admin123", True),
    ("test@pagodalabs.com", "password123", True),
    ("user@test.com", "wrongpass", False),
    ("invalid@test.com", "pass123", False),
    ("", "", False),
    ("user@test.com", "", False),
    ("", "pass123", False),
])
def test_login_parametrized(email, password, expected):
    """Parametrized test for various login scenarios"""
    result = login(email, password)
    assert result == expected, f"Login({email}, {password}) should return {expected}"


# Test with setup and teardown
def test_login_with_setup_teardown(setup_teardown, valid_credentials):
    """Test login with setup and teardown operations"""
    email, password = valid_credentials
    result = login(email, password)
    assert result is True, "Login should succeed with valid credentials"


# Test class grouping (Bonus)
class TestLoginValidation:
    """Group related login validation tests"""
    
    def test_sql_injection_attempt(self):
        """Test that SQL injection attempts are handled safely"""
        result = login("admin' OR '1'='1", "password")
        assert result is False, "SQL injection attempt should fail"
    
    def test_special_characters_in_password(self):
        """Test login with special characters (if supported)"""
        # This would depend on actual password requirements
        result = login("user@test.com", "p@ss!23#")
        assert result is False, "Should fail for non-matching password"
    
    def test_whitespace_handling(self):
        """Test that whitespace is not trimmed (strict matching)"""
        result = login(" user@test.com ", "pass123")
        assert result is False, "Whitespace should not be automatically trimmed"


# Custom markers (Bonus)
@pytest.mark.smoke
def test_basic_login_smoke():
    """Smoke test for basic login functionality"""
    assert login("user@test.com", "pass123") is True


@pytest.mark.regression
def test_login_regression():
    """Regression test for login functionality"""
    # Test multiple scenarios
    assert login("user@test.com", "pass123") is True
    assert login("user@test.com", "wrongpass") is False
    assert login("", "") is False


if __name__ == "__main__":
    # Run tests with pytest
    pytest.main([__file__, "-v", "--tb=short"])
