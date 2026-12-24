import os

try:
    from data.local_secrets import LocalSecrets
    EMAIL = LocalSecrets.EMAIL
    PASSWORD = LocalSecrets.PASSWORD
except ImportError:
    EMAIL = os.getenv("TEST_EMAIL")
    PASSWORD = os.getenv("TEST_PASSWORD")

class TestData:
    sign_in_info = {"email": EMAIL, "password": PASSWORD}

    register_info = ("+972123456789", "user@test.com", "Test1234!", "Test1234!")

    profile_phone = "1234567893"