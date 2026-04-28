import random

def number_guessing_game():
	secret_number = random.randint(1, 100)

	print("welcome to the number guessing game!")
	print("I'm thinking of a number between 1 to 100")
	attempts = 0
	
	while True:
		guess = input("Take a guess: ")
		
		if not guess.isdigit():
			print("please enter a valid number!")
			continue
		guess = int(guess)
		attempts += 1
		if guess < secret_number:
			print("Too low! Try again.")
		elif guess > secret_number:
			print("too high! Try again.")
		else:
			print(f"congratulation! you guessed the right number in {attempts} attempts, ")
			break
number_guessing_game() 



