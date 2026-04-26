import random

# Get input from user
user_words = input("Enter words separated by commas: ").lower()

# Convert input into list
words = user_words.split(",")
words = [word.strip() for word in words]

# Choose random word
word = random.choice(words)

# Initialize game variables
guessed_word = ["_"] * len(word)
attempts = 6
guessed_letters = []

print("\nWelcome to Hangman Game!")
print("Guess the word letter by letter.\n")

# Game loop
while attempts > 0:
    print("Word:", " ".join(guessed_word))
    print("Attempts left:", attempts)
    print("Guessed letters:", guessed_letters)

    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("Already guessed!\n")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in word:
        print("Correct!\n")
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
    else:
        print("Wrong!\n")
        attempts -= 1

    # Check if word is fully guessed
    if "_" not in guessed_word:
        print("You guessed the word:", word)
        break

# If player fails
if "_" in guessed_word:
    print("Game Over! The word was:", word)
