"""
Q5. Selenium / Python Automation (20 points)

This script demonstrates:
- Selenium WebDriver automation
- Element locators and wait handling
- Assertions and error handling
- Screenshot capture on failure (Bonus)
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from datetime import datetime
import os


class LoginAutomation:
    """Class to handle login automation with proper error handling and reporting"""
    
    def __init__(self, driver_path=None):
        """Initialize the WebDriver"""
        self.driver = None
        self.wait = None
        self.screenshot_dir = "screenshots"
        
        # Create screenshots directory if it doesn't exist
        if not os.path.exists(self.screenshot_dir):
            os.makedirs(self.screenshot_dir)
    
    def setup_driver(self):
        """Setup Chrome WebDriver with options"""
        options = webdriver.ChromeOptions()
        options.add_argument('--start-maximized')
        options.add_argument('--disable-blink-features=AutomationControlled')
        
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)
        
    def capture_screenshot(self, name="failure"):
        """Capture screenshot with timestamp"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{self.screenshot_dir}/{name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        print(f"Screenshot saved: {filename}")
        return filename
    
    def login(self, url, email, password):
        """
        Perform login operation with proper wait handling and assertions
        
        Args:
            url: Login page URL
            email: User email
            password: User password
            
        Returns:
            bool: True if login successful, False otherwise
        """
        try:
            # Step 1: Open the login page
            print(f"Opening URL: {url}")
            self.driver.get(url)
            
            # Wait for page to load
            self.wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
            
            # Step 2: Locate and enter email
            print("Entering email...")
            email_field = self.wait.until(
                EC.presence_of_element_located((By.ID, "email"))
            )
            email_field.clear()
            email_field.send_keys(email)
            
            # Step 3: Locate and enter password
            print("Entering password...")
            password_field = self.wait.until(
                EC.presence_of_element_located((By.ID, "password"))
            )
            password_field.clear()
            password_field.send_keys(password)
            
            # Step 4: Click the login button
            print("Clicking login button...")
            login_button = self.wait.until(
                EC.element_to_be_clickable((By.ID, "login"))
            )
            login_button.click()
            
            # Step 5: Wait for navigation and verify dashboard URL
            print("Waiting for navigation to dashboard...")
            self.wait.until(
                EC.url_contains("/dashboard"),
                message="Failed to navigate to dashboard"
            )
            
            # Step 6: Verify the current URL
            current_url = self.driver.current_url
            print(f"Current URL: {current_url}")
            
            assert "/dashboard" in current_url, f"Login failed - Expected '/dashboard' in URL, got: {current_url}"
            
            print("✓ Login successful!")
            return True
            
        except TimeoutException as e:
            print(f"✗ Timeout Error: {e}")
            self.capture_screenshot("timeout_failure")
            return False
            
        except NoSuchElementException as e:
            print(f"✗ Element Not Found: {e}")
            self.capture_screenshot("element_not_found")
            return False
            
        except AssertionError as e:
            print(f"✗ Assertion Failed: {e}")
            self.capture_screenshot("assertion_failure")
            return False
            
        except Exception as e:
            print(f"✗ Unexpected Error: {e}")
            self.capture_screenshot("unexpected_failure")
            return False
    
    def cleanup(self):
        """Close the browser and cleanup resources"""
        if self.driver:
            print("Closing browser...")
            self.driver.quit()


def main():
    """Main execution function"""
    # Configuration
    LOGIN_URL = "https://example.com/login"
    EMAIL = "test@pagodalabs.com"
    PASSWORD = "password123"
    
    # Initialize automation
    automation = LoginAutomation()
    
    try:
        # Setup driver
        automation.setup_driver()
        
        # Perform login
        success = automation.login(LOGIN_URL, EMAIL, PASSWORD)
        
        if success:
            print("\n" + "="*50)
            print("TEST PASSED: Login automation completed successfully")
            print("="*50)
        else:
            print("\n" + "="*50)
            print("TEST FAILED: Login automation failed")
            print("="*50)
            
    finally:
        # Always cleanup
        automation.cleanup()


if __name__ == "__main__":
    main()
