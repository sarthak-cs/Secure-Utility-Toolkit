from pathlib import Path
from crypto import encrypt_file, decrypt_file
from hashing import calculate_hash
from getpass import getpass
from psswrd import generate_password
from cryptography.exceptions import InvalidTag

def ask_file() -> Path:
    while True:
        file = Path(input("Enter file path or 0 to exit: ").strip())

        if file == Path("0"):
            print("Exiting...\n")
            exit()

        if not file:
            print("File path cannot be empty. Try again.\n")
            continue
        
        if file.exists():
            return file

        print("File not found. Try again.\n")

def ask_password() -> str:
    password = getpass("Enter password: ").strip()
    if not password:
        print("Password cannot be empty.\n")
        return ask_password()
    return password

def main() -> None:
    while True:
        print("=== Secure Utility Toolkit ===")
        choice = input("1. Encrypt File\n2. Decrypt File\n3. Generate SHA-256 Hash\n4. Generate Secure Password\n5. Exit\nChoose an option: ").strip()
        if choice == "1":
            file = ask_file()
            password = ask_password()
            output = encrypt_file(file, password)
            if output.exists():
                delete = input("Delete original file? (Y/N): ").strip().lower()

                if delete == "y":
                    print(f"Deleting original file: {file}\n")
                    file.unlink()
            print(f"Encrypted: {output}\n")

        elif choice == "2":
            file = ask_file()
            if file.suffix != ".enc":
                print("Please select a .enc file.\n")
                return
            password = ask_password()
            try:
                output = decrypt_file(file, password)
                delete = input("Delete encrypted file? (Y/N): ").strip().lower()
                if delete == "y":
                    print(f"Deleting encrypted file: {file}\n")
                    file.unlink()
                print(f"Decrypted: {output}\n")

            except InvalidTag:
                print("Incorrect password or corrupted file.\n")

            except ValueError as e:
                print(f"Value Error: {e}\n")

            except OSError as e:
                print(f"File Error: {e}\n")

        elif choice == "3":
            file = ask_file()
            hash_value = calculate_hash(file)
            if hash_value:
                print(f"SHA-256 Hash: {hash_value}\n")

        elif choice == "4":
            try:
                length = int(input("Enter the length of the password (minimum 8 characters): "))
                if length < 8 or length > 128:
                    print("Password length must be between 8 and 128 characters.\n")
                    continue
            except ValueError:
                print("Invalid input. Please enter a number.\n")
                continue
            else:
                output_pass = generate_password(length)
                print(f"Generated Password: {output_pass}\n")


        elif choice == "5":
            print("Exiting...\n")
            return

        else:
            print("Invalid choice.\n")

if __name__ == "__main__":
    main()