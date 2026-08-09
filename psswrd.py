import secrets
import string

def generate_password(length: int) -> str:
    pool = string.ascii_letters + string.digits + string.punctuation
    pswd = []
    pswd.append(secrets.choice(string.ascii_lowercase))
    pswd.append(secrets.choice(string.ascii_uppercase))
    pswd.append(secrets.choice(string.digits))
    pswd.append(secrets.choice(string.punctuation))

    for _ in range(length - 4):
        pswd.append(secrets.choice(pool))

    secrets.SystemRandom().shuffle(pswd)

    return "".join(pswd)
