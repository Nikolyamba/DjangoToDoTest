import secrets
import string

def generate_ultra_unique_id(length=16):
    symbols = string.ascii_letters + string.digits
    id = "".join(secrets.choice(symbols) for _ in range(length))
    return id


def generate_link_code(length=6):
    chars = string.ascii_uppercase + string.digits
    return "".join(secrets.choice(chars) for _ in range(length))