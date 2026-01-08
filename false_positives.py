# False positive test file
# These patterns should NOT trigger secret detection alerts

from typing import Optional
from dataclasses import dataclass
from enum import Enum

# ✅ SAFE: Type constructor patterns (Rust-like)
# password = Password::new()  # This is a comment showing safe pattern
# secret = Secret::from_string(value)

# ✅ SAFE: Function definitions - NOT actual secrets
def password(user_input: str) -> str:
    """Validate a password - this is a function, not a secret"""
    return user_input.strip()

def validate_password(pwd: str) -> bool:
    """Check password strength - function definition"""
    return len(pwd) >= 8

def get_password_hash(password: str) -> str:
    """Hash a password - function definition"""
    import hashlib
    return hashlib.sha256(password.encode()).hexdigest()

def set_password(user_id: int, new_password: str) -> None:
    """Set user password - function definition"""
    pass

# ✅ SAFE: Method definitions in classes
class UserService:
    def password(self) -> str:
        """Return password field - method definition"""
        return self._password
    
    def validate_password(self, pwd: str) -> bool:
        """Validate password - method definition"""
        return True
    
    def reset_password(self, user_id: int) -> None:
        """Reset password - method definition"""
        pass

# ✅ SAFE: Environment variable references (not actual values)
password = os.environ.get("PASSWORD")
db_password = os.getenv("DB_PASSWORD")
api_key = os.environ["API_KEY"]
secret_key = os.environ.get("SECRET_KEY", "default")

# ✅ SAFE: Config file references
password = config["password"]
secret = settings.get("secret_key")
api_key = app.config["API_KEY"]

# ✅ SAFE: Placeholder/template values
PASSWORD = "${PASSWORD}"
API_KEY = "{{API_KEY}}"
DATABASE_URL = "${DATABASE_URL:-postgres://localhost/dev}"
SECRET = "%SECRET%"

# ✅ SAFE: Parameter names in function signatures
def authenticate(username: str, password: str) -> bool:
    """Authenticate user - password is a parameter name"""
    pass

def connect_database(host: str, password: str, port: int = 5432):
    """Connect to database - password is a parameter"""
    pass

# ✅ SAFE: Type annotations and dataclasses
@dataclass
class Credentials:
    username: str
    password: str  # This is a field definition, not a value
    api_key: Optional[str] = None

# ✅ SAFE: Documentation strings and comments
"""
Configuration Guide:
- password: Set via PASSWORD environment variable
- api_key: Set via API_KEY environment variable
- secret: Never commit secrets to version control
"""

# ✅ SAFE: Enum definitions
class FieldName(Enum):
    PASSWORD = "password"
    API_KEY = "api_key"
    SECRET = "secret"

# ✅ SAFE: Dictionary key names
FIELD_NAMES = {
    "password": "user_password",
    "api_key": "user_api_key",
    "secret_key": "app_secret"
}

# ✅ SAFE: Empty or obviously fake values
TEST_PASSWORD = ""
EMPTY_SECRET = None
PLACEHOLDER_KEY = "YOUR_API_KEY_HERE"
EXAMPLE_TOKEN = "example-token-replace-me"
FAKE_PASSWORD = "password123"  # Common placeholder

# ✅ SAFE: Import statements
from password_validator import PasswordValidator
from secret_manager import SecretManager
import password_generator

# ✅ SAFE: Logging field names (not values)
logger.info("Updating password field")
logger.debug("API key field accessed")
print("Password validation complete")

# ✅ SAFE: SQL column names
CREATE_TABLE = """
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(255),
    password VARCHAR(255),
    api_key VARCHAR(255)
);
"""

# ✅ SAFE: Validation error messages
raise ValueError("Password must be at least 8 characters")
assert api_key is not None, "API key is required"

# ✅ SAFE: Regular expressions for validation
PASSWORD_PATTERN = r"^(?=.*[A-Za-z])(?=.*\d)[A-Za-z\d]{8,}$"
API_KEY_FORMAT = r"^[a-zA-Z0-9_-]{32}$"

# ✅ SAFE: Constants for field names
PASSWORD_FIELD = "password"
API_KEY_HEADER = "X-API-Key"
SECRET_HEADER = "Authorization"
