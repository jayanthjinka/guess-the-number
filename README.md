# Guess the Number

A simple command-line number guessing game built with Python.

## Features

- Generate a random number between 1 and 100.
- Accept guesses from the user.
- Track the number of attempts.
- Validate non-numeric input.
- End the game when the correct number is guessed.
- Display the final number of attempts.

## Requirements

- Python 3.x
- No external dependencies.

## How to Run

From the project directory:

```text
python3 guess_the_number.py
```

## Usage

When the application starts, it generates a random number between 1 and 100 and displays instructions.

Enter a number when prompted.

- If the guess is lower than the target number, the program asks you to try a higher number.
- If the guess is higher than the target number, the program asks you to try a lower number.
- If the guess is correct, the program displays a success message and the number of attempts.

Non-numeric input is rejected and the program asks the user to enter a whole number.

## Project Structure

```text
guess-the-number/
├── guess_the_number.py
└── README.md
```

## Implementation

The project is implemented as a single-file procedural Python program using Python's built-in `random` module and standard input/output.

No external packages, databases, APIs, or services are required.
