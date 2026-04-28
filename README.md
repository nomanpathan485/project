Number Guessing Game (Python)

A simple command-line number guessing game built using Python. The program generates a random number between 1 and 100, and the player tries to guess it in as few attempts as possible.

📌 Features
Random number generation between 1 and 100
User-friendly prompts and feedback
Input validation (only accepts numeric values)
Tracks number of attempts
Provides hints ("Too high" / "Too low")

🚀 How It Works

The program randomly selects a number between 1 and 100.
The user is prompted to guess the number.
After each guess:
If the guess is too low → user is informed
If the guess is too high → user is informed
If correct → game ends with success message
The program also counts how many attempts the user made.
🛠️ Requirements

Python 3.x
No external libraries required (uses built-in random module)

▶️ How to Run
Save the script as number_guessing_game.py
Open terminal or command prompt
Run the following command:
python number_guessing_game.py

📂 Code Overview
random.randint(1, 100) → Generates the secret number
input() → Takes user input
isdigit() → Validates numeric input
while True loop → Keeps the game running until the correct guess

💡 Example Output
Welcome to the number guessing game!

I'm thinking of a number between 1 to 100

Take a guess: 50
Too low! Try again.

Take a guess: 75
Too high! Try again.

Take a guess: 63
Congratulations! You guessed the right number in 3 attempts.

📈 Future Improvements

Add difficulty levels (easy, medium, hard)
Limit number of attempts
Add scoring system
GUI version using Tkinter or PyGame

👨‍💻 Author
Noman pathan
