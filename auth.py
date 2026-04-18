"""User authentication module."""

import hashlib
import secrets

class UserAuth:
    def __init__(self):
        self.users = {}
    
    def hash_password(self, password: str) -> str:
        """Hash a password with a random salt."""
        salt = secrets.token_hex(16)
        hashed = hashlib.sha256((salt + password).encode()).hexdigest()
        return f"{salt}:{hashed}"
    
    def register(self, username: str, password: str) -> bool:
        """Register a new user."""
        if username in self.users:
            return False
        self.users[username] = self.hash_password(password)
        return True
    
    def login(self, username: str, password: str) -> bool:
        """Verify user credentials."""
        if username not in self.users:
            return False
        salt, stored_hash = self.users[username].split(":")
        check_hash = hashlib.sha256((salt + password).encode()).hexdigest()
        return check_hash == stored_hash
