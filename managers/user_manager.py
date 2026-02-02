import json
import os
from models.user import User

class UserManager:
    def __init__(self, file_path='user_stats.json'):
        self.file_path = file_path
        self.users = {}
        self.load()

    def load(self):
        if os.path.exists(self.file_path):
            try:
                with open(self.file_path, 'r') as f:
                    data = json.load(f)
                    for name, stats in data.items():
                        self.users[name] = User(name, stats)
            except json.JSONDecodeError:
                print("Warning: Could not load user stats, starting fresh.")

    def save(self):
        data = {name: user.to_dict() for name, user in self.users.items()}
        with open(self.file_path, 'w') as f:
            json.dump(data, f, indent=4)

    def get_user(self, name):
        if name not in self.users:
            self.users[name] = User(name)
        return self.users[name]