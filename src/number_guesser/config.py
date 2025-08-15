# src/number_guesser/config.py

class GameConfig:
    # Default game settings
    MIN_NUMBER = 1
    MAX_NUMBER = 100
    INITIAL_SCORE = 100
    SCORE_DECREMENT = 10
    MAX_ATTEMPTS = 10

    # Difficulty levels
    DIFFICULTY_LEVELS = {
        "easy": {
            "MIN_NUMBER": 1,
            "MAX_NUMBER": 50,
            "INITIAL_SCORE": 150,
            "SCORE_DECREMENT": 10,
            "MAX_ATTEMPTS": 15
        },
        "medium": {
            "MIN_NUMBER": 1,
            "MAX_NUMBER": 100,
            "INITIAL_SCORE": 100,
            "SCORE_DECREMENT": 10,
            "MAX_ATTEMPTS": 10
        },
        "hard": {
            "MIN_NUMBER": 1,
            "MAX_NUMBER": 200,
            "INITIAL_SCORE": 80,
            "SCORE_DECREMENT": 15,
            "MAX_ATTEMPTS": 7
        }
    }