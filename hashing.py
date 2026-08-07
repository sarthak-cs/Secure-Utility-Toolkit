import hashlib

def calculate_hash(file):

    if not file.exists():
        print("File not found.")
        return None
    else:
        with open(file, "rb") as f:
            content = f.read()
        hash_value = hashlib.sha256(content).hexdigest()
        return hash_value
