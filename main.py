#!/usr/bin/env python3

from words import load_words
from core.typing_game import TypingGame
from managers.user_manager import UserManager
from ui.mode1_ui import TimeAttackUI
from ui.mode2_ui import MovingQueueUI

def show_leaderboard(user_manager):
    print("Select mode for leaderboard:")
    mode_choice = input("Mode (1 or 2): ").strip()
    if mode_choice == '1':
        mode = 'mode1'
    elif mode_choice == '2':
        mode = 'mode2'
    else:
        print("Invalid. Defaulting to mode1.")
        mode = 'mode1'
    
    print("Select difficulty:")
    difficulty = input("Difficulty (easy, medium, hard): ").strip().lower()
    if difficulty not in ['easy', 'medium', 'hard']:
        print("Invalid. Defaulting to easy.")
        difficulty = 'easy'
    
    # Get all users with stats for this mode/diff
    leaderboard = []
    for name, user in user_manager.users.items():
        if mode in user.stats and difficulty in user.stats[mode] and user.stats[mode][difficulty]['total_games'] > 0:
            leaderboard.append((name, user.get_avg_cps(mode, difficulty)))
    
    if not leaderboard:
        print("No stats available for this mode/difficulty.")
        return
    
    # Sort by avg_cps descending
    leaderboard.sort(key=lambda x: x[1], reverse=True)
    
    print(f"\nLeaderboard for Mode {mode[-1]} {difficulty.capitalize()}:")
    for i, (name, avg) in enumerate(leaderboard[:10], 1):  # Top 10
        print(f"{i}. {name}: {avg:.2f} CPS")

def main():
    user_manager = UserManager()
    while True:
        print("\nWelcome to Ream Lime Typing Speed Game!")
        print("1. Start Game")
        print("2. Show Leaderboard")
        print("3. Exit")
        choice = input("Choose (1, 2, or 3): ").strip()
        if choice == '2':
            show_leaderboard(user_manager)
            continue
        elif choice == '3':
            break
        elif choice != '1':
            print("Invalid choice.")
            continue
        
        user_name = input("Enter your name: ").strip()
        if not user_name:
            user_name = "Player"

        user = user_manager.get_user(user_name)

        print("Select game mode:")
        print("1. Time Attack (word by word)")
        print("2. Moving Queue (words move left)")
        mode_choice = input("Mode (1 or 2): ").strip()
        if mode_choice == '1':
            mode = 'mode1'
        elif mode_choice == '2':
            mode = 'mode2'
        else:
            print("Invalid choice. Defaulting to Mode 1.")
            mode = 'mode1'

        word_dict = load_words()
        print("Select difficulty: easy, medium, hard")
        difficulty = input("Difficulty: ").strip().lower()
        while difficulty not in word_dict:
            print("Invalid. Choose: easy, medium, hard")
            difficulty = input("Difficulty: ").strip().lower()
        words = word_dict[difficulty]
        print(f"Selected {difficulty} with {len(words)} words.")

        try:
            duration = int(input("Enter time to play in seconds (default 60): ").strip() or 60)
        except ValueError:
            duration = 60

        game = TypingGame(words, duration=duration, mode=mode)
        if mode == 'mode1':
            ui = TimeAttackUI(game, user_name, user, mode, difficulty)
        else:
            ui = MovingQueueUI(game, user_name, user, mode, difficulty)
        ui.run()

        # Update user stats
        user.update(game, mode, difficulty)
        user_manager.save()

        # Show leaderboard for this mode/difficulty
        print("\nYour updated leaderboard:")
        leaderboard = []
        for name, u in user_manager.users.items():
            if mode in u.stats and difficulty in u.stats[mode] and u.stats[mode][difficulty]['total_games'] > 0:
                leaderboard.append((name, u.get_avg_cps(mode, difficulty)))
        if leaderboard:
            leaderboard.sort(key=lambda x: x[1], reverse=True)
            for i, (name, avg) in enumerate(leaderboard[:10], 1):
                print(f"{i}. {name}: {avg:.2f} CPS")

if __name__ == "__main__":
    main()