import hashlib
import os

def hash_password(password, salt=None):
    """Hashes a password with a salt."""
    if salt is None:
        salt = os.urandom(16)
    
    hashed_password = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return salt + hashed_password

def verify_password(stored_password, provided_password):
    """Verifies a password against a stored hash."""
    salt = stored_password[:16]
    stored_hash = stored_password[16:]
    
    hashed_password = hashlib.pbkdf2_hmac('sha256', provided_password.encode('utf-8'), salt, 100000)
    return hashed_password == stored_hash
