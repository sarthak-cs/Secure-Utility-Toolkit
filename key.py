import hashlib

def generate_key(password, salt):
    # Derive a key from the password and salt using PBKDF2
    key = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 100000)
    return key

