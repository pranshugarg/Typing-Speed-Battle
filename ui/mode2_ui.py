import curses
from ui.base_ui import BaseTypingUI

class MovingQueueUI(BaseTypingUI):
    def __init__(self, game, user_name, user, mode, difficulty):
        super().__init__(game, user_name, user, mode, difficulty)
        self.active_words = []
        self.shift_interval = {'easy': 1000, 'medium': 700, 'hard': 500}[self.difficulty]
        self.shift_timer = 0

    def _set_instructions(self, height):
        self.stdscr.addstr(height - 2, 0, "Type the leftmost word and press Enter. Words move left; missed words count as errors.")

    def _main(self, stdscr):
        self.stdscr = stdscr
        curses.curs_set(1)
        self.stdscr.nodelay(True)
        self._setup_windows()
        self.active_words = [self.game.words[i] for i in range(min(5, len(self.game.words)))]
        self.game.current_word_index = 5
        self.game.start()
        self._game_loop()

    def _update_display(self):
        stats = self.game.get_stats()
        # Clear previous
        self.stdscr.move(self.status_y, 0)
        self.stdscr.clrtoeol()
        self.stdscr.addstr(self.status_y, 0, f"Time Left: {stats['time_left']:.1f}s | CPS: {stats['cps']:.1f} | Accuracy: {stats['accuracy']:.1f}% | Correct: {stats['correct']} | Incorrect: {stats['incorrect']}")
        
        # Queue
        self.stdscr.move(self.word_y, 0)
        self.stdscr.clrtoeol()
        if self.active_words:
            queue_str = ' '.join(self.active_words)
            self.stdscr.addstr(self.word_y, 0, f"Queue: {queue_str}")
        else:
            self.stdscr.addstr(self.word_y, 0, "No more words!")
        
        # Input display
        self.stdscr.move(self.input_y, 0)
        self.stdscr.clrtoeol()
        self.stdscr.addstr(self.input_y, 0, f"Your input: {self.current_input}")
        
        self.stdscr.refresh()

    def _handle_input(self):
        try:
            key = self.stdscr.getch()
            if key == curses.KEY_ENTER or key in [10, 13]:
                input_str = self.current_input.strip()
                if input_str.lower() == 'quit':
                    self.quit = True
                    self.game.quit = True
                elif self.active_words and input_str == self.active_words[0]:
                    # Correct
                    self.game.correct_words += 1
                    self.game.total_keystrokes += len(input_str)
                    self.game.correct_keystrokes += len(input_str)
                    self.game.correct_characters += len(input_str)
                    self.active_words.pop(0)
                    if self.game.current_word_index < len(self.game.words):
                        self.active_words.append(self.game.words[self.game.current_word_index])
                        self.game.current_word_index += 1
                    if not self.active_words:
                        self.game.is_running = False
                elif self.active_words:
                    self.game.miss_word()  # wrong input
                self.current_input = ""
            elif key == curses.KEY_BACKSPACE or key == 127:
                self.current_input = self.current_input[:-1]
            elif 32 <= key <= 126:
                self.current_input += chr(key)
        except:
            pass

    def _game_loop(self):
        while not self.quit and self.game.is_running:
            self._update_display()
            self._handle_input()
            self.shift_timer += 50
            if self.shift_timer >= self.shift_interval:
                if self.active_words:
                    self.game.miss_word()
                    self.active_words.pop(0)
                    if self.game.current_word_index < len(self.game.words):
                        self.active_words.append(self.game.words[self.game.current_word_index])
                        self.game.current_word_index += 1
                    if not self.active_words:
                        self.game.is_running = False
                self.shift_timer = 0
            curses.napms(50)
        self.game.end()
        self._show_results()