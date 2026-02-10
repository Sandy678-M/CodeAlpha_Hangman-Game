import random

# List of predefined words
words = ["python", "apple", "chair", "house", "river"]

# Select a random word
secret_word = random.choice(words)

# Variables
guessed_letters = []
attempts_left = 6

print("🎯 Welcome to Hangman!")
print("You have 6 incorrect guesses.\n")

# Game loop
while attempts_left > 0:
    # Display the word with guessed letters
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("Word:", display_word.strip())
    print("Guessed letters:", guessed_letters)
    print("Attempts left:", attempts_left)

    # Check if player won
    if "_" not in display_word:
        print("\n🎉 Congratulations! You guessed the word correctly.")
        break

    # Take input
    guess = input("\nEnter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single alphabet letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in secret_word:
        print("✅ Good guess!\n")
    else:
        print("❌ Wrong guess!\n")
        attempts_left -= 1

# Game over
if attempts_left == 0:
    print("💀 Game Over! The word was:", secret_word)
