# Q6 - Selenium-Based Pytest Tests

## Overview
Q6 has been completely refactored to use **Selenium WebDriver** for all tests, following the same pattern as Q5.

## Key Changes

### 1. **Removed Mock Functions**
- Deleted the mock `login()` function
- All tests now use real browser automation via Selenium

### 2. **Added SeleniumLoginHelper Class**
- Centralized login logic using Selenium WebDriver
- Handles element location, waits, and navigation
- Returns boolean success/failure

### 3. **Updated All Test Functions**
- Every test now accepts `browser` fixture
- Uses Selenium WebDriver to interact with web elements
- Proper explicit waits with `WebDriverWait`
- Element location using `By.ID`, `By.CLASS_NAME`, etc.

### 4. **Browser Fixture**
- Configured with headless Chrome
- Proper setup and teardown
- Function-scoped for test isolation

## Test Categories

### Basic Tests
- `test_valid_login()` - Valid credentials
- `test_valid_login_with_fixture()` - Using fixtures
- `test_invalid_login()` - Wrong password
- `test_empty_login()` - Empty fields
- `test_empty_email()` - Missing email
- `test_empty_password()` - Missing password

### Advanced Tests
- `test_nonexistent_user()` - Non-existent account
- `test_case_sensitive_email()` - Email case sensitivity
- `test_multiple_valid_users()` - Multiple accounts

### Parametrized Tests
- `test_login_parametrized()` - Multiple scenarios in one test

### Test Classes
- `TestLoginValidation` - Grouped security tests
  - SQL injection attempts
  - Special characters
  - Whitespace handling

### Marked Tests
- `@pytest.mark.smoke` - Critical functionality
- `@pytest.mark.regression` - Existing features

## Configuration Files

### pytest.ini
Created to register custom markers and configure pytest behavior:
- Registers smoke, regression, and selenium markers
- Sets test discovery patterns
- Configures output options

## Running Tests

```bash
# Run all tests
python -m pytest q6_pytest_login_tests.py -v

# Run only smoke tests
python -m pytest q6_pytest_login_tests.py -m smoke -v

# Run only regression tests
python -m pytest q6_pytest_login_tests.py -m regression -v

# Skip specific markers
python -m pytest q6_pytest_login_tests.py -m "not smoke" -v
```

## Selenium Features Used

1. **WebDriver Setup** - Chrome with headless mode
2. **Element Locators** - By.ID, By.CLASS_NAME
3. **Explicit Waits** - WebDriverWait with expected conditions
4. **Element Interactions** - send_keys(), click(), clear()
5. **Navigation** - get(), current_url
6. **Exception Handling** - TimeoutException

## Alignment with Q5

Both Q5 and Q6 now follow the same Selenium-based approach:
- Q5: Standalone Selenium automation script with class-based structure
- Q6: Pytest-based Selenium tests with fixtures and parametrization

## Notes

- Tests require a real login page URL (currently using placeholder)
- Replace `LOGIN_URL` with actual application URL
- Tests will fail with placeholder URL (expected behavior)
- All tests are properly structured for real-world usage
