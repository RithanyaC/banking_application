import hashlib
import secrets
import hmac

ITERATIONS = 600000


def hash_password(password):
    salt = secrets.token_hex(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        ITERATIONS
    ).hex()

    return f"{ITERATIONS}${salt}${password_hash}"


def verify_password(password, stored_hash):
    iterations, salt, original_hash = stored_hash.split("$")

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        int(iterations)
    ).hex()

    return hmac.compare_digest(new_hash, original_hash)