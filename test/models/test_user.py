import unittest
from models.user import User

class MockGame:
    def __init__(self, cps, elapsed):
        self.cps = cps
        self.elapsed = elapsed
        self.end_time = 100
        self.start_time = 100 - elapsed
        self.duration = elapsed

    def get_cps(self):
        return self.cps

class TestUser(unittest.TestCase):
    def setUp(self):
        self.user = User("test_user")

    def test_initial_stats(self):
        self.assertEqual(self.user.get_avg_cps('mode1', 'easy'), 0.0)
        self.assertEqual(self.user.get_total_games('mode1', 'easy'), 0)

    def test_update_stats(self):
        game = MockGame(10.0, 60)
        self.user.update(game, 'mode1', 'easy')
        self.assertEqual(self.user.get_avg_cps('mode1', 'easy'), 10.0)
        self.assertEqual(self.user.get_total_games('mode1', 'easy'), 1)

        # Second game
        game2 = MockGame(20.0, 60)
        self.user.update(game2, 'mode1', 'easy')
        self.assertAlmostEqual(self.user.get_avg_cps('mode1', 'easy'), 15.0)

    def test_to_dict(self):
        game = MockGame(10.0, 60)
        self.user.update(game, 'mode1', 'easy')
        stats = self.user.to_dict()
        self.assertIn('mode1', stats)
        self.assertIn('easy', stats['mode1'])
        self.assertEqual(stats['mode1']['easy']['avg_cps'], 10.0)

if __name__ == '__main__':
    unittest.main()