# Number Guesser Game

This is a simple number guessing game implemented in Python. The game generates a random number within a specified range, and the user has to guess it. Hints are provided for incorrect guesses, and a scoring system tracks the user's performance.

## Features

- Generates a random number within a configurable range.
- Provides hints (higher/lower) for incorrect guesses.
- Implements a scoring system that decreases with each incorrect guess.
- User-friendly interface.
- Input validation.

## Project Structure

```
.  
├── src/
│   └── number_guesser/
│       ├── __init__.py
│       ├── config.py       # Game configuration (e.g., number range, initial score)
│       ├── game.py         # Core game logic
│       └── utils.py        # Utility functions (e.g., input validation)
├── main.py             # Entry point of the game
├── README.md           # Project description and instructions
└── requirements.txt    # Python dependencies
```

## Setup and Run

1.  **Clone the repository (if applicable):**

    ```bash
    git clone <repository_url>
    cd Number-Guesser-Game
    ```

2.  **Create a virtual environment (recommended):**

    ```bash
    python -m venv venv
    ```

3.  **Activate the virtual environment:**

    -   **Windows:**

        ```bash
        .\venv\Scripts\activate
        ```

    -   **macOS/Linux:**

        ```bash
        source venv/bin/activate
        ```

4.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

5.  **Run the game:**

    ```bash
    python main.py
    ```

## How to Play

1.  The game will ask you to guess a number within a specified range.
2.  Enter your guess.
3.  If your guess is incorrect, you will receive a hint (e.g., "Too high!" or "Too low!") and your score will decrease.
4.  Keep guessing until you find the correct number.
5.  Your final score will be displayed.

Enjoy the game!