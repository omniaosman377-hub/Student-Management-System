import secrets
from getpass import getpass
from werkzeug.security import generate_password_hash

username = input("Choose admin username: ").strip()
password = getpass("Choose a strong password: ")
confirm_password = getpass("Confirm password: ")

if not username or not password:
    raise ValueError("Username and password cannot be empty.")

if password != confirm_password:
    raise ValueError("Passwords do not match.")

if len(password) < 12:
    raise ValueError("Use a password of at least 12 characters.")

secret_key = secrets.token_hex(32)
password_hash = generate_password_hash(password)

with open(".env", "w", encoding="utf-8") as file:
    file.write(f"SECRET_KEY={secret_key}\n")
    file.write(f"ADMIN_USERNAME={username}\n")
    file.write(f"ADMIN_PASSWORD_HASH={password_hash}\n")

print("Security settings saved successfully.")