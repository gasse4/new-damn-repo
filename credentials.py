# Python credentials test file
# This file contains intentional secret patterns for E2E testing

# ❌ VULNERABLE: AWS Credentials
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

# ❌ VULNERABLE: Database connection strings
POSTGRES_URL = "postgres://admin:SuperSecretPass123@localhost:5432/mydb"
MYSQL_URL = "mysql://root:MySqlPassword!@db.example.com:3306/production"
MONGODB_URL = "mongodb://dbuser:MongoDBSecret@cluster0.mongodb.net/app"

# ❌ VULNERABLE: OAuth Tokens
OAUTH_TOKEN = "ya29.a0AfH6SMBqvPqGgK9sT2mM1xH7nJ2kL3oP4rQ5tU6vW7xY8zA9bC0dE1fG2hI3jK4"

# ❌ VULNERABLE: JWT Token (real format)
JWT_SECRET = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c"

# ❌ VULNERABLE: Generic API Keys
API_KEY = "api_key_a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6"
SECRET_KEY = "sk_live_abc123def456ghi789jkl012mno345pqr678stu901"

# ❌ VULNERABLE: GitHub Token
GITHUB_TOKEN = "ghp_1234567890abcdefghijklmnopqrstuvwxyz"

# ❌ VULNERABLE: Stripe Keys
STRIPE_SECRET_KEY = "sk_live_51H4gKJL1234567890abcdefghij"
STRIPE_TEST_KEY = "sk_test_51H4gKJL1234567890abcdefghij"

# ❌ VULNERABLE: Twilio
TWILIO_API_KEY = "SK1234567890abcdef1234567890abcdef"

# ❌ VULNERABLE: Azure Key
AZURE_STORAGE_KEY = "DefaultEndpointsProtocol=https;AccountName=myaccount;AccountKey=abc123def456/ghi789jkl012mno345pqr678stu901vwx234yz5678901234567890123456+abc123/de=="

# ❌ VULNERABLE: GCP Service Account (simplified)
GCP_SERVICE_KEY = "google_service_key_abc123def456ghi789"

# ❌ VULNERABLE: Private Key Header
SSH_PRIVATE_KEY = """-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEA0Z3VS5JJcds3xfn/ygWyf8CoTsh3qYDJPU5VGtXY1g...
-----END RSA PRIVATE KEY-----"""

# ❌ VULNERABLE: Bearer Token
BEARER_TOKEN = "Bearer eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3M..."

# ❌ VULNERABLE: Environment Export
# export SECRET_API_KEY=verysecretvalue12345678

def get_credentials():
    """Return database credentials - this is intentionally insecure"""
    return {
        "password": "hardcodedPassword123!",
        "db_password": "productionDbSecret",
        "api_secret": "MyApiSecretToken12345"
    }


class Config:
    """Configuration with hardcoded secrets"""
    DATABASE_PASSWORD = "ConfigClassSecret123"
    REDIS_PASSWORD = "RedisSecretPassword!"
    
    # ❌ VULNERABLE: Flask Secret Key pattern
    SECRET_KEY = "flask-secret-key-should-be-random-but-its-not"
