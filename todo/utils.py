import secrets
import string

def generate_ultra_unique_id(length=16):
    symbols = string.ascii_letters + string.digits
    id = "".join(secrets.choice(symbols) for _ in range(length))
    return id