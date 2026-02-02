import curses
from abc import ABC, abstractmethod

class BaseTypingUI(ABC):
    def __init__(self, game, user_name, user, mode, difficulty):
        self.game = game
        self.user_name = user_name
        self.user = user
        self.mode = mode
        self.difficulty = difficulty
        self.stdscr = None
        self.quit = False
        self.current_input = ""

    def run(self):
        curses.wrapper(self._main)

    def _main(self, stdscr):
        self.stdscr = stdscr
        curses.curs_set(1)
        self.stdscr.nodelay(True)
        self._setup_windows()
        self.game.start()
        self._game_loop()

    def _setup_windows(self):
        height, width = self.stdscr.getmaxyx()
        # Title
        self.stdscr.addstr(0, 0, f"Ream Lime Typing Speed Game - Mode {self.mode[-1]} {self.difficulty.capitalize()} - Welcome {self.user_name} (Avg CPS: {self.user.get_avg_cps(self.mode, self.difficulty):.1f})!", curses.A_BOLD)
        # Status bar
        self.status_y = 2
        # Word display
        self.word_y = 4
        # Input display
        self.input_y = 6
        # Instructions
        self._set_instructions(height)

    @abstractmethod
    def _set_instructions(self, height):
        pass

    @abstractmethod
    def _update_display(self):
        pass

    @abstractmethod
    def _handle_input(self):
        pass

    def _game_loop(self):
        while not self.quit and self.game.is_running:
            self._update_display()
            self._handle_input()
            curses.napms(50)
        self.game.end()
        self._show_results()

    def _show_results(self):
        self.stdscr.clear()
        stats = self.game.get_stats()
        self.stdscr.addstr(0, 0, f"Game Over, {self.user_name}!", curses.A_BOLD)
        self.stdscr.addstr(2, 0, "Session Stats:")
        self.stdscr.addstr(3, 0, f"  CPS: {stats['cps']:.1f}")
        self.stdscr.addstr(4, 0, f"  Accuracy: {stats['accuracy']:.1f}%")
        self.stdscr.addstr(5, 0, f"  Correct Words: {stats['correct']}")
        self.stdscr.addstr(6, 0, f"  Incorrect Words: {stats['incorrect']}")
        self.stdscr.addstr(7, 0, f"  Correct Characters: {stats['correct_chars']}")
        self.stdscr.addstr(8, 0, f"  Total Keystrokes: {stats['total_keystrokes']}")
        self.stdscr.addstr(9, 0, f"  Time Played: {stats['elapsed']:.1f}s")
        self.stdscr.addstr(11, 0, f"Overall Stats (Mode {self.mode[-1]} {self.difficulty.capitalize()}):")
        self.stdscr.addstr(12, 0, f"  Total Games: {self.user.get_total_games(self.mode, self.difficulty)}")
        self.stdscr.addstr(13, 0, f"  Total Time: {self.user.get_total_time(self.mode, self.difficulty):.1f}s")
        self.stdscr.addstr(14, 0, f"  Avg CPS: {self.user.get_avg_cps(self.mode, self.difficulty):.1f}")
        self.stdscr.addstr(16, 0, "Press any key to exit.")
        self.stdscr.refresh()
        self.stdscr.getch()