class User:
    def __init__(self, name, stats=None):
        self.name = name
        if stats is None:
            self.stats = {}
        else:
            self.stats = stats
        # Ensure modes and difficulties exist
        difficulties = ['easy', 'medium', 'hard']
        for mode in ['mode1', 'mode2']:
            if mode not in self.stats:
                self.stats[mode] = {}
            for diff in difficulties:
                if diff not in self.stats[mode]:
                    self.stats[mode][diff] = {'total_games': 0, 'total_time': 0.0, 'avg_cps': 0.0}

    def update(self, game, mode, difficulty):
        """Update user stats after a game for a specific mode and difficulty."""
        s = self.stats[mode][difficulty]
        old_games = s['total_games']
        s['total_games'] += 1
        elapsed = game.end_time - game.start_time if game.end_time else game.duration
        s['total_time'] += elapsed
        new_cps = game.get_cps()
        s['avg_cps'] = (s['avg_cps'] * old_games + new_cps) / s['total_games']

    def get_avg_cps(self, mode, difficulty):
        return self.stats[mode][difficulty]['avg_cps']

    def get_total_games(self, mode, difficulty):
        return self.stats[mode][difficulty]['total_games']

    def get_total_time(self, mode, difficulty):
        return self.stats[mode][difficulty]['total_time']

    def to_dict(self):
        return self.stats