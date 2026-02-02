import unittest
import os
import json
from managers.user_manager import UserManager
from models.user import User

class TestUserManager(unittest.TestCase):
    def setUp(self):
        self.file_path = 'test_user_stats.json'
        if os.path.exists(self.file_path):
            os.remove(self.file_path)
        self.manager = UserManager(self.file_path)

    def tearDown(self):
        if os.path.exists(self.file_path):
            os.remove(self.file_path)

    def test_get_user_new(self):
        user = self.manager.get_user("alice")
        self.assertIsInstance(user, User)
        self.assertEqual(user.name, "alice")

    def test_get_user_existing(self):
        user1 = self.manager.get_user("bob")
        user2 = self.manager.get_user("bob")
        self.assertEqual(user1, user2)

    def test_save_load(self):
        user = self.manager.get_user("charlie")
        # Simulate update
        user.stats['mode1']['easy']['total_games'] = 1
        user.stats['mode1']['easy']['avg_cps'] = 15.0
        self.manager.save()

        # New manager
        manager2 = UserManager(self.file_path)
        user2 = manager2.get_user("charlie")
        self.assertEqual(user2.get_total_games('mode1', 'easy'), 1)
        self.assertEqual(user2.get_avg_cps('mode1', 'easy'), 15.0)

if __name__ == '__main__':
    unittest.main()