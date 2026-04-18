"""Tests for the auth module."""

import unittest
from auth import UserAuth

class TestUserAuth(unittest.TestCase):
    def setUp(self):
        self.auth = UserAuth()
    
    def test_register_success(self):
        self.assertTrue(self.auth.register("alice", "password123"))
    
    def test_register_duplicate(self):
        self.auth.register("alice", "password123")
        self.assertFalse(self.auth.register("alice", "password456"))
    
    def test_login_correct(self):
        self.auth.register("alice", "password123")
        self.assertTrue(self.auth.login("alice", "password123"))
    
    def test_login_wrong_password(self):
        self.auth.register("alice", "password123")
        self.assertFalse(self.auth.login("alice", "wrong"))
    
    def test_login_nonexistent_user(self):
        self.assertFalse(self.auth.login("bob", "password123"))

if __name__ == "__main__":
    unittest.main()
