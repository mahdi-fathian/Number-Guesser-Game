# src/number_guesser/game.py

import random
from .config import GameConfig
from .utils import validate_input, get_yes_no_input

class NumberGuesserGame:
    def __init__(self):
        self.secret_number = 0
        self.min_number = GameConfig.MIN_NUMBER
        self.max_number = GameConfig.MAX_NUMBER
        self.initial_score = GameConfig.INITIAL_SCORE
        self.score_decrement = GameConfig.SCORE_DECREMENT
        self.max_attempts = GameConfig.MAX_ATTEMPTS
        self.score = self.initial_score
        self.attempts = 0
        self.game_history = []

    def _customize_settings(self):
        print("\n--- Customize Game Settings ---")
        self.min_number = validate_input("Enter minimum number (e.g., 1): ", int, "Invalid input. Please enter a valid integer.", lambda x: x >= 0)
        self.max_number = validate_input("Enter maximum number (e.g., 100): ", int, "Invalid input. Please enter a valid integer.", lambda x: x > self.min_number)
        self.initial_score = validate_input("Enter initial score (e.g., 100): ", int, "Invalid input. Please enter a valid integer.", lambda x: x > 0)
        self.score_decrement = validate_input("Enter score decrement per wrong guess (e.g., 10): ", int, "Invalid input. Please enter a valid integer.", lambda x: x > 0 and x <= self.initial_score)
        self.max_attempts = validate_input("Enter maximum attempts (e.g., 10): ", int, "Invalid input. Please enter a valid integer.", lambda x: x > 0)
        print("Custom settings applied!")

    def _set_difficulty(self):
        print("\nSelect a difficulty level:")
        for level in GameConfig.DIFFICULTY_LEVELS.keys():
            print(f"- {level.capitalize()}")

        while True:
            choice = input("Enter your choice (easy, medium, hard): ").lower()
            if choice in GameConfig.DIFFICULTY_LEVELS:
                settings = GameConfig.DIFFICULTY_LEVELS[choice]
                self.min_number = settings["MIN_NUMBER"]
                self.max_number = settings["MAX_NUMBER"]
                self.initial_score = settings["INITIAL_SCORE"]
                self.score_decrement = settings["SCORE_DECREMENT"]
                self.max_attempts = settings["MAX_ATTEMPTS"]
                print(f"Difficulty set to {choice.capitalize()}.")
                break
            else:
                print("Invalid difficulty level. Please choose from easy, medium, or hard.")

    def _generate_secret_number(self):
        self.secret_number = random.randint(self.min_number, self.max_number)

    def _get_guess(self):
        prompt = f"Guess a number between {self.min_number} and {self.max_number}: "
        error_message = "Invalid input. Please enter a valid number."
        condition_func = lambda x: self.min_number <= x <= self.max_number
        return validate_input(prompt, int, error_message, condition_func)

    def _provide_hint(self, guess):
        if guess < self.secret_number:
            print("Too low! Try a higher number.")
            return "Too low"
        elif guess > self.secret_number:
            print("Too high! Try a lower number.")
            return "Too high"
        return "Correct"

    def _update_score(self):
        self.score -= self.score_decrement
        if self.score < 0:
            self.score = 0

    def play(self):
        print("Welcome to the Number Guesser Game!")
        if get_yes_no_input("Do you want to customize game settings? (yes/no): "):
            self._customize_settings()
        else:
            self._set_difficulty()
        self._generate_secret_number()
        self.score = self.initial_score
        self.attempts = 0
        self.game_history = []

        while self.attempts < self.max_attempts:
            print(f"\nYour current score: {self.score}")
            print(f"Attempts left: {self.max_attempts - self.attempts}")
            guess = self._get_guess()
            self.attempts += 1

            if guess == self.secret_number:
                print(f"Congratulations! You guessed the number {self.secret_number} in {self.attempts} attempts.")
                print(f"Final score: {self.score}")
                break
            else:
                hint = self._provide_hint(guess)
                self._update_score()
                self.game_history.append({"guess": guess, "hint": hint})
                if self.score == 0:
                    print("Your score has reached 0. Game Over!")
                    print(f"The secret number was {self.secret_number}.")
                    break
        else:
            print("\nYou've run out of attempts. Game Over!")
            print(f"The secret number was {self.secret_number}.")

    def _display_game_history(self):
        if not self.game_history:
            print("No game history to display.")
            return

        print("\n--- Game History ---")
        for i, entry in enumerate(self.game_history):
            print(f"Attempt {i+1}: Guessed {entry['guess']}, Hint: {entry['hint']}")
        print("--------------------")

        if get_yes_no_input("Do you want to play again? (yes/no): "):
            self.play()
        else:
            self._display_game_history()
            print("Thanks for playing!")