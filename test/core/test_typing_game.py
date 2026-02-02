import unittest
import time
from core.typing_game import TypingGame

class TestTypingGame(unittest.TestCase):
    def setUp(self):
        self.words = ["apple", "banana", "cherry"]
        self.game = TypingGame(self.words, duration=10, mode='mode1')

    def test_initial_state(self):
        self.assertFalse(self.game.is_running)
        self.assertEqual(self.game.correct_words, 0)
        self.assertEqual(self.game.incorrect_words, 0)

    def test_check_word_correct(self):
        self.game.start()
        result = self.game.check_word("apple")
        self.assertEqual(self.game.correct_words, 1)
        self.assertEqual(self.game.incorrect_words, 0)
        self.assertTrue(result)

    def test_check_word_incorrect(self):
        self.game.start()
        result = self.game.check_word("wrong")
        self.assertEqual(self.game.correct_words, 0)
        self.assertEqual(self.game.incorrect_words, 1)
        self.assertTrue(result)

    def test_get_cps(self):
        self.game.start()
        time.sleep(0.1)  # Simulate time
        self.game.correct_characters = 10  # 10 chars in 0.1s = 100 CPS
        cps = self.game.get_cps()
        self.assertGreater(cps, 90)  # Approximate

    def test_get_stats(self):
        self.game.start()
        self.game.correct_words = 5
        self.game.incorrect_words = 1
        stats = self.game.get_stats()
        self.assertEqual(stats['correct'], 5)
        self.assertEqual(stats['incorrect'], 1)
        self.assertIn('cps', stats)

    def test_miss_word(self):
        self.game.miss_word()
        self.assertEqual(self.game.incorrect_words, 1)

if __name__ == '__main__':
    unittest.main()