# vulnerable.py
import subprocess
import pickle
import yaml
import hashlib
import requests
from flask import render_template_string

# ❌ VULNERABLE: Command injection via subprocess
def run_command(user_input):
    subprocess.call(user_input, shell=True)

# ❌ VULNERABLE: Unsafe deserialization
def load_data(data):
    return pickle.loads(data)

# ❌ VULNERABLE: Unsafe YAML load
def parse_config(yaml_str):
    return yaml.load(yaml_str)

# ❌ VULNERABLE: SSTI
def render_user_template(template):
    return render_template_string(template)

# ❌ VULNERABLE: Hardcoded password
DATABASE_PASSWORD = "super_secret_password_123"

# ❌ VULNERABLE: Weak crypto (MD5)
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

# ❌ VULNERABLE: Path traversal
def read_file(filename):
    return open(filename).read()

# ❌ VULNERABLE: SSRF
def fetch_url(url):
    return requests.get(url).text

# ❌ VULNERABLE: Eval
def calculate(expr):
    return eval(expr)
