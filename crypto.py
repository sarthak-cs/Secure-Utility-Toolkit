import hashlib
import os
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

SALT_SIZE = 16
NONCE_SIZE = 12
PBKDF2_ITERATIONS = 100_000


def derive_key(password: str, salt: bytes) -> bytes:
    #Derive a 256-bit AES key from the user's password.
    return hashlib.pbkdf2_hmac("sha256", password.encode(), salt, PBKDF2_ITERATIONS)


def encrypt_file(file: Path, password: str) -> Path:
    """
    Encrypt a file using AES-GCM.
    The encrypted file format is:
    [16-byte salt][12-byte nonce][ciphertext + Auth Tag]
    """

    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)

    key = derive_key(password, salt)
    aesgcm = AESGCM(key)

    with file.open("rb") as f:
        plaintext = f.read()

    ciphertext = aesgcm.encrypt(nonce, plaintext, None)

    output_file = file.with_suffix(file.suffix + ".enc")

    with output_file.open("wb") as f:
        f.write(salt + nonce + ciphertext)

    return output_file


def decrypt_file(file: Path, password: str) -> Path:
    """
    Decrypt an encrypted .enc file.
    """

    with file.open("rb") as f:
        content = f.read()

    if len(content) < SALT_SIZE + NONCE_SIZE + 16:  # 16 bytes for the minimum Auth-tag size
        raise ValueError("File is too short to be a valid encrypted file.")

    salt = content[:SALT_SIZE]
    nonce = content[SALT_SIZE:SALT_SIZE + NONCE_SIZE]
    ciphertext = content[SALT_SIZE + NONCE_SIZE:]

    key = derive_key(password, salt)
    aesgcm = AESGCM(key)

    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    output_file = file.with_suffix("")

    with output_file.open("wb") as f:
        f.write(plaintext)

    return output_file