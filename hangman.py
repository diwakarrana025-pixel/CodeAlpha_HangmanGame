
import random
# List of 5 predefined words
words = ["python", "computer", "coding", "developer", "program"]
# Randomly select a word
secret_word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_attempts = 6
print("===== WELCOME TO HANGMAN GAME =====")
while wrong_guesses < max_attempts:
    # Display the word with hidden letters
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("\nWord:", display_word)
    print("Wrong guesses left:", max_attempts - wrong_guesses)
    # Check if the word is completely guessed
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break
    guess = input("Guess a letter: ").lower()
    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet.")
        continue
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue
    guessed_letters.append(guess)
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
else:
    print("\nGame Over!")
    print("The correct word was:", secret_word)
print("\n===== THANK YOU FOR PLAYING =====")
