import hashlib
from pathlib import Path

def calculate_hash(file: Path) -> str:
    sha = hashlib.sha256()

    with file.open("rb") as f:
        while chunk := f.read(64 * 1024):  # Read in 64KB chunks
            sha.update(chunk)

    return sha.hexdigest()
