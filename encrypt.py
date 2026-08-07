from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os


def encrypt_file(file, key, salt):
    nonce = os.urandom(12)
    aesgcm = AESGCM(key)
    with open(file, "rb") as f:
        data = f.read()
    enc = aesgcm.encrypt(nonce, data, None)
    opfile = file.with_suffix(file.suffix + ".enc")
    with open(opfile, "wb") as f:
        f.write(salt + nonce + enc)
    return opfile
