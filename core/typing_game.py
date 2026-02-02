import time
import threading

class TypingGame:
    def __init__(self, words, duration=60, mode='mode1'):
        self.words = words
        self.duration = duration  # in seconds
        self.mode = mode
        self.current_word_index = 0
        self.correct_words = 0
        self.incorrect_words = 0
        self.total_keystrokes = 0
        self.correct_keystrokes = 0
        self.correct_characters = 0
        self.start_time = None
        self.end_time = None
        self.is_running = False
        self.timer_thread = None
        self.quit = False

    def start(self):
        self.start_time = time.time()
        self.is_running = True
        self.timer_thread = threading.Thread(target=self._timer)
        self.timer_thread.start()

    def _timer(self):
        end_time = self.start_time + self.duration
        while time.time() < end_time and self.is_running and not self.quit:
            time.sleep(0.1)
        self.is_running = False

    def end(self):
        self.end_time = time.time()
        if self.timer_thread and self.timer_thread.is_alive():
            self.timer_thread.join()

    def check_word(self, user_input):
        if not self.is_running:
            return False
        target = self.words[self.current_word_index]
        self.total_keystrokes += len(user_input)
        if user_input == target:
            self.correct_words += 1
            self.correct_keystrokes += len(user_input)
            self.correct_characters += len(user_input)
        else:
            self.incorrect_words += 1
        self.current_word_index += 1
        if self.current_word_index >= len(self.words):
            self.is_running = False
            return False
        return True

    def miss_word(self):
        self.incorrect_words += 1

    def get_time_left(self):
        if not self.start_time:
            return self.duration
        elapsed = time.time() - self.start_time
        return max(0, self.duration - elapsed)

    def get_cps(self):
        if not self.start_time:
            return 0
        elapsed = time.time() - self.start_time
        if elapsed == 0:
            return 0
        return self.correct_characters / elapsed

    def get_accuracy(self):
        if self.total_keystrokes == 0:
            return 100.0
        return (self.correct_keystrokes / self.total_keystrokes) * 100

    def get_current_word(self):
        if self.current_word_index < len(self.words):
            return self.words[self.current_word_index]
        return None

    def get_stats(self):
        elapsed = 0
        if self.end_time and self.start_time:
            elapsed = self.end_time - self.start_time
        elif self.start_time:
            elapsed = time.time() - self.start_time
        return {
            'correct': self.correct_words,
            'incorrect': self.incorrect_words,
            'cps': self.get_cps(),
            'accuracy': self.get_accuracy(),
            'time_left': self.get_time_left(),
            'correct_chars': self.correct_characters,
            'elapsed': elapsed,
            'game_mode': self.mode,
            'total_keystrokes': self.total_keystrokes
        }