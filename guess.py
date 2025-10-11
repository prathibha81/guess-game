import random


class GuessingGame:
    def __init__(self, min=1, max=100):
        self.min = min
        self.max = max
        self.number_to_guess = random.randint(min, max)
        self.attempts = 0
        self.max_attempts = 7

    def play(self):
        print(f"Welcome to the Guessing Game! I'm thinking of a number between {self.min} and {self.max}.")
        print(f"You have {self.max_attempts} attempts to guess the number.")

        while self.attempts < self.max_attempts:
            try:
                guess = int(input("Enter your guess: "))
            except ValueError:
                print("Invalid input. Please enter an integer.")
                continue

            self.attempts += 1

            if guess < self.min or guess > self.max:
                print(f"Please guess a number within the range {self.min} to {self.max}.")
                continue

            if guess < self.number_to_guess:
                print("Too low!")
            elif guess > self.number_to_guess:
                print("Too high!")
            else:
                print(f"Congratulations! You've guessed the number {self.number_to_guess} in {self.attempts} attempts.")
                break
        else:
            print(f"Game Over, you've used all your attempts. The number was {self.number_to_guess}.")
    
if __name__== "__main__":
     while True:
        game = GuessingGame()
        game.play()
        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != 'yes':
             print("Thank you for playing! Goodbye!")
             break