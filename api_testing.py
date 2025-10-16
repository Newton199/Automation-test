"""
Bonus Question (Optional – 10 points)

Task: Test JSON API response using Requests library
Verify that the user role is "admin"

API Response:
{"user": {"id": 12, "name": "Aarav", "role": "admin"}}
"""

import requests
import pytest
from typing import Dict, Any


class APITester:
    """Class to handle API testing with proper error handling"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()
    
    def get_user(self, user_id: int) -> requests.Response:
        """
        Get user information from API
        
        Args:
            user_id: User ID to fetch
            
        Returns:
            Response object
        """
        url = f"{self.base_url}/user/{user_id}"
        response = self.session.get(url)
        return response
    
    def verify_user_role(self, user_id: int, expected_role: str) -> bool:
        """
        Verify user role matches expected value
        
        Args:
            user_id: User ID to check
            expected_role: Expected role value
            
        Returns:
            bool: True if role matches, False otherwise
        """
        try:
            response = self.get_user(user_id)
            response.raise_for_status()
            
            data = response.json()
            actual_role = data["user"]["role"]
            
            return actual_role == expected_role
            
        except (requests.RequestException, KeyError, ValueError) as e:
            print(f"Error: {e}")
            return False


# Basic Test (As per question requirement)
def test_user_role_basic():
    """Basic test to verify user role is admin"""
    response = requests.get("https://api.pagodalabs.com/user/12")
    data = response.json()
    assert data["user"]["role"] == "admin", f"Expected role 'admin', got '{data['user']['role']}'"


# Enhanced Tests with Better Error Handling
def test_user_role_with_status_check():
    """Test user role with HTTP status code verification"""
    response = requests.get("https://api.pagodalabs.com/user/12")
    
    # Verify HTTP status code
    assert response.status_code == 200, f"Expected status 200, got {response.status_code}"
    
    # Verify response is JSON
    assert response.headers.get('Content-Type') == 'application/json', "Response should be JSON"
    
    # Parse JSON
    data = response.json()
    
    # Verify structure
    assert "user" in data, "Response should contain 'user' key"
    assert "role" in data["user"], "User object should contain 'role' key"
    
    # Verify role value
    assert data["user"]["role"] == "admin", f"Expected role 'admin', got '{data['user']['role']}'"


def test_user_role_with_timeout():
    """Test user role with timeout handling"""
    try:
        response = requests.get("https://api.pagodalabs.com/user/12", timeout=5)
        response.raise_for_status()
        
        data = response.json()
        assert data["user"]["role"] == "admin"
        
    except requests.Timeout:
        pytest.fail("Request timed out")
    except requests.RequestException as e:
        pytest.fail(f"Request failed: {e}")


def test_user_complete_structure():
    """Test complete user object structure"""
    response = requests.get("https://api.pagodalabs.com/user/12")
    response.raise_for_status()
    
    data = response.json()
    user = data["user"]
    
    # Verify all expected fields
    assert "id" in user, "User should have 'id' field"
    assert "name" in user, "User should have 'name' field"
    assert "role" in user, "User should have 'role' field"
    
    # Verify field values
    assert user["id"] == 12, f"Expected user ID 12, got {user['id']}"
    assert user["name"] == "Aarav", f"Expected name 'Aarav', got '{user['name']}'"
    assert user["role"] == "admin", f"Expected role 'admin', got '{user['role']}'"


def test_user_role_with_class():
    """Test using APITester class"""
    api = APITester("https://api.pagodalabs.com")
    
    # Verify role
    is_admin = api.verify_user_role(12, "admin")
    assert is_admin is True, "User 12 should have admin role"


# Parametrized Tests for Multiple Users
@pytest.mark.parametrize("user_id,expected_name,expected_role", [
    (12, "Aarav", "admin"),
    # Add more test cases as needed
])
def test_user_data_parametrized(user_id, expected_name, expected_role):
    """Parametrized test for multiple users"""
    response = requests.get(f"https://api.pagodalabs.com/user/{user_id}")
    response.raise_for_status()
    
    data = response.json()
    user = data["user"]
    
    assert user["id"] == user_id
    assert user["name"] == expected_name
    assert user["role"] == expected_role


# Test with Mock Response (for offline testing)
def test_user_role_with_mock(requests_mock):
    """Test with mocked API response"""
    # Mock the API response
    mock_response = {
        "user": {
            "id": 12,
            "name": "Aarav",
            "role": "admin"
        }
    }
    
    requests_mock.get(
        "https://api.pagodalabs.com/user/12",
        json=mock_response,
        status_code=200
    )
    
    # Test
    response = requests.get("https://api.pagodalabs.com/user/12")
    data = response.json()
    
    assert data["user"]["role"] == "admin"


# Test Error Scenarios
def test_user_not_found():
    """Test handling of non-existent user"""
    response = requests.get("https://api.pagodalabs.com/user/99999")
    
    # Should return 404 for non-existent user
    assert response.status_code == 404, "Should return 404 for non-existent user"


def test_invalid_user_id():
    """Test handling of invalid user ID"""
    response = requests.get("https://api.pagodalabs.com/user/invalid")
    
    # Should return 400 for invalid user ID
    assert response.status_code in [400, 404], "Should return error for invalid user ID"


# Advanced: Test with Authentication
def test_user_role_with_auth():
    """Test API with authentication headers"""
    headers = {
        "Authorization": "Bearer YOUR_API_TOKEN",
        "Content-Type": "application/json"
    }
    
    response = requests.get(
        "https://api.pagodalabs.com/user/12",
        headers=headers
    )
    
    response.raise_for_status()
    data = response.json()
    
    assert data["user"]["role"] == "admin"


# Test Response Time
def test_api_response_time():
    """Test that API responds within acceptable time"""
    import time
    
    start_time = time.time()
    response = requests.get("https://api.pagodalabs.com/user/12")
    end_time = time.time()
    
    response_time = end_time - start_time
    
    assert response_time < 2.0, f"API response time {response_time}s exceeds 2s threshold"
    assert response.status_code == 200


# Comprehensive Test Suite
class TestUserAPI:
    """Comprehensive test suite for User API"""
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup for each test"""
        self.base_url = "https://api.pagodalabs.com"
        self.user_id = 12
    
    def test_get_user_success(self):
        """Test successful user retrieval"""
        response = requests.get(f"{self.base_url}/user/{self.user_id}")
        assert response.status_code == 200
    
    def test_user_role_is_admin(self):
        """Test user role is admin"""
        response = requests.get(f"{self.base_url}/user/{self.user_id}")
        data = response.json()
        assert data["user"]["role"] == "admin"
    
    def test_user_id_matches(self):
        """Test user ID matches requested ID"""
        response = requests.get(f"{self.base_url}/user/{self.user_id}")
        data = response.json()
        assert data["user"]["id"] == self.user_id
    
    def test_user_name_is_aarav(self):
        """Test user name is Aarav"""
        response = requests.get(f"{self.base_url}/user/{self.user_id}")
        data = response.json()
        assert data["user"]["name"] == "Aarav"


if __name__ == "__main__":
    # Run the basic test
    print("Running basic API test...")
    try:
        test_user_role_basic()
        print("✓ Test passed: User role is admin")
    except AssertionError as e:
        print(f"✗ Test failed: {e}")
    except Exception as e:
        print(f"✗ Error: {e}")
    
    # Run all tests with pytest
    print("\nRunning all tests with pytest...")
    pytest.main([__file__, "-v", "--tb=short"])
