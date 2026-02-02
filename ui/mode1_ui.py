import curses
from ui.base_ui import BaseTypingUI

class TimeAttackUI(BaseTypingUI):
    def _set_instructions(self, height):
        self.stdscr.addstr(height - 2, 0, "Type the word and press Enter. Type 'quit' and Enter to quit.")

    def _update_display(self):
        stats = self.game.get_stats()
        # Clear previous
        self.stdscr.move(self.status_y, 0)
        self.stdscr.clrtoeol()
        self.stdscr.addstr(self.status_y, 0, f"Time Left: {stats['time_left']:.1f}s | CPS: {stats['cps']:.1f} | Accuracy: {stats['accuracy']:.1f}% | Correct: {stats['correct']} | Incorrect: {stats['incorrect']}")
        
        # Current word
        self.stdscr.move(self.word_y, 0)
        self.stdscr.clrtoeol()
        current_word = self.game.get_current_word()
        if current_word:
            self.stdscr.addstr(self.word_y, 0, f"Word {self.game.current_word_index + 1}: {current_word}")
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
                else:
                    self.game.check_word(input_str)
                self.current_input = ""
            elif key == curses.KEY_BACKSPACE or key == 127:
                self.current_input = self.current_input[:-1]
            elif 32 <= key <= 126:
                self.current_input += chr(key)
        except:
            pass