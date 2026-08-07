from hashing import calculate_hash
from encrypt import encrypt_file
from key import generate_key
from pathlib import Path
import secrets

if __name__ == "__main__":
    file = Path(input("Enter the file path to encrypt: ").strip())
    password = input("Enter the password: ").strip()
    salt = secrets.token_bytes(16)
    key = generate_key(password, salt)
    output_file = encrypt_file(file, key)