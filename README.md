# Secure Utility Toolkit

A command-line file security utility written in Python that provides password-based file encryption and decryption, SHA-256 hashing, and secure password generation.

The project was built to understand and implement the complete workflow behind password-based file encryption using established cryptographic primitives.

> **Educational project:** This project is intended for learning and experimentation. For highly sensitive real-world data, use established and professionally audited encryption software.

---

## Features

* **File Encryption**

  * AES-256-GCM authenticated encryption
  * Password-based key derivation using PBKDF2-HMAC-SHA256
  * Random 16-byte salt
  * Random 12-byte nonce
  * Encrypted files are stored with the `.enc` extension
  * If the generated `.enc` output file already exists, it is overwritten.

* **File Decryption**

  * Decrypt files using the original password
  * Detects incorrect passwords and modified/corrupted encrypted files through AES-GCM authentication
  * If the decrypted output file already exists, it is overwritten.

* **Password Generator**

  * Uses Python's `secrets` module for cryptographically secure random generation
  * Configurable length from 8 to 128 characters
  * Guarantees at least one lowercase letter, uppercase letter, digit, and punctuation character

* **SHA-256 File Hashing**

  * Calculates the SHA-256 digest of a file
  * Uses chunked reading to avoid loading the entire file into memory

* **Optional File Deletion**

  * After successful encryption, the user can choose whether to delete the original file
  * After successful decryption, the user can choose whether to delete the encrypted file
  * Deletion bypasses the Windows Recycle Bin through direct filesystem deletion

* **CLI Interface**

  * Simple interactive command-line interface
  * Passwords are entered using `getpass` and are not displayed on the terminal

---

## How the Encryption Works

The application does **not** use the user's password directly as the AES key.

Instead:

```
             Password
                 │
        Random 16-byte Salt
                 │
       PBKDF2-HMAC-SHA256
        100,000 iterations
                 │
          32-byte AES Key
                 │
     AES-256-GCM + Random 12-byte Nonce
                 │
       Ciphertext + Auth Tag
```

The password itself is never stored in the encrypted file.

### Why PBKDF2?

Human-generated passwords are not suitable as raw AES keys.

PBKDF2 derives a fixed-length cryptographic key from the password while making password guessing more computationally expensive.

A random salt ensures that the same password does not always produce the same derived key.

### Why AES-GCM?

AES-GCM provides authenticated encryption.

It provides:

* **Confidentiality** - the plaintext cannot be directly read without the key.
* **Integrity/authentication** - modifications to the ciphertext are detected during decryption.

If an incorrect password is supplied, PBKDF2 produces a different key. AES-GCM authentication then fails and the encrypted data is rejected.

---

## Encrypted File Format

Encrypted files use the following binary structure:

```
 Salt (16 Bytes) │  Nonce (12 Bytes) │ Ciphertext + AuthTag
```

The salt and nonce are **not secret** and therefore can safely be stored alongside the ciphertext.

The password and derived AES key are **never stored**.

The authentication tag is **16 bytes** and is included at the end of the AES-GCM ciphertext returned by the ```cryptography``` library.

---

## Project Structure

```
Secure-Utility-Toolkit/
│
├── main.py
├── crypto.py
├── hashing.py
├── psswrd.py
├── requirements.txt
└── README.md
```

### `main.py`

Handles:

* CLI menu
* User input
* File selection
* Password input
* Encryption/decryption workflow
* Password generation workflow
* SHA-256 hashing workflow

### `crypto.py`

Contains the cryptographic functionality:

* PBKDF2 key derivation
* AES-GCM encryption
* AES-GCM decryption
* Salt and nonce generation
* Encrypted file creation and parsing

### `hashing.py`

Calculates SHA-256 hashes using chunked file reading.

Files are processed in 64 KB chunks instead of loading the entire file into memory.

### `psswrd.py`

Generates cryptographically secure random passwords using Python's `secrets` module.

---

## Installation

### Requirements

* Python 3.10+ recommended
* `cryptography`

Clone the repository:

```bash
git clone https://github.com/sarthak-cs/Secure-Utility-Toolkit.git
cd Secure-Utility-Toolkit
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run:

```bash
python main.py
```

The application provides the following options:

```
=== Secure Utility Toolkit ===

1. Encrypt File
2. Decrypt File
3. Generate SHA-256 Hash
4. Generate Password
5. Exit
```

### Encrypt a file

1. Select **Encrypt File**
2. Enter the file path
3. Enter the password
4. The encrypted file is created with `.enc`
5. Choose whether to delete the original file

Example:

```
document.pdf
      |
encrypt
      |
document.pdf.enc
```

### Decrypt a file

1. Select **Decrypt File**
2. Select a `.enc` file
3. Enter the original password
4. The application verifies and decrypts the file
5. Choose whether to delete the encrypted file

### Generate a password

Select **Generate Password** and enter a length between 8 and 128 characters.

The generator guarantees inclusion of:

* lowercase characters
* uppercase characters
* digits
* punctuation

### Generate a SHA-256 hash

Select **Generate SHA-256 Hash** and provide the file path.

The file is processed in chunks to keep memory usage low.

---

## Security Design

| Component           | Implementation      |
| ------------------- | ------------------- |
| Key derivation      | PBKDF2-HMAC-SHA256  |
| PBKDF2 iterations   | 100,000             |
| Derived key         | 32 bytes / 256 bits |
| Encryption          | AES-256-GCM         |
| Salt                | 16 random bytes     |
| Nonce               | 12 random bytes     |
| Password generation | `secrets`           |
| File hashing        | SHA-256             |

---

## Security Considerations

### Password security

The encryption security ultimately depends heavily on the password.

A weak password can still be guessed through password-guessing attacks.

The password generator can be used to create stronger random passwords.

### Salt

The salt is randomly generated for every encryption operation.

It is stored in the encrypted file because it does not need to remain secret.

### Nonce

AES-GCM requires nonce uniqueness for a given key.

A fresh random 12-byte nonce is generated for every encryption operation and stored alongside the ciphertext.

### Authentication

AES-GCM provides an authentication tag.

If the encrypted file is modified or the wrong password is supplied, authentication fails and the plaintext is not accepted.

---

## File Deletion

The application uses Python's filesystem deletion mechanism when the user chooses to delete the original file.

This removes the file from the normal filesystem namespace and does not send it to the Windows Recycle Bin.

However:

> **This should not be considered secure file wiping.**

Deleting a file does not guarantee that every physical copy of its previous data has been destroyed, particularly on modern storage devices such as SSDs.

The project therefore intentionally does not claim to provide forensic-grade secure deletion.

---

## Current Limitation: Large Files

The current encryption and decryption implementation reads the entire file into memory:

```python
plaintext = f.read()
```

Therefore, memory usage increases with file size.

For example, encrypting a multi-gigabyte file can require several gigabytes of available memory because both plaintext and ciphertext may exist in memory during processing.

SHA-256 hashing does not have this limitation because it processes the file incrementally in 64 KB chunks.

### Future improvement

A future version could implement streaming/incremental encryption and decryption to reduce memory consumption for very large files.

---

## Testing

The application has been tested with:

- Normal text file
- Image file
- PDF file
- Empty file
- Large file (**~637 MB**)
- Incorrect password
- Modified `.enc` file
- Renamed `.enc` file
- Nonexistent file
- Empty password
- Invalid menu input
- Invalid password length
- Existing encrypted output file
- Existing decrypted output file


***The original and decrypted files produced matching SHA-256 hashes, confirming that the decrypted data matched the original data.***

---

## Future Improvements

Possible future versions may include:

* Folder encryption/decryption
* Streaming encryption for large files
* GUI frontend
* Better output-file conflict handling
* More comprehensive automated tests
* Configuration options
* Cross-platform packaging
* Improved encrypted-file metadata/versioning

The cryptographic layer is intentionally separated from the CLI so that a future GUI can reuse the same encryption and decryption functions.

---

## Disclaimer

This software is an educational cybersecurity project.

It is not intended to replace professionally audited encryption tools for protecting highly sensitive information.

The project uses established cryptographic primitives through the Python `cryptography` library rather than implementing cryptographic algorithms from scratch.

---
## Author

**Sarthak Tyagi**

* GitHub: https://github.com/sarthak-cs
* LinkedIn: https://www.linkedin.com/in/sarthak-tyagi-cs

---

## License

This project is open-source and available under the MIT License.
