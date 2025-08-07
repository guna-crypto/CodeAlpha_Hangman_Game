import random

# Predefined list of 5 words
word_list = ['apple', 'house', 'train', 'plant', 'table']
chosen_word = random.choice(word_list)
guessed_letters = []
tries = 6

# Create a display version of the word with underscores
display_word = ['_'] * len(chosen_word)

print("Welcome to Hangman!")
print("Guess the word letter by letter.")
print("You have 6 incorrect guesses.\n")

# Main game loop
while tries > 0 and '_' in display_word:
    print('Word: ' + ' '.join(display_word))
    print(f"Guessed letters: {', '.join(guessed_letters)}")
    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.\n")
        continue

    if guess in guessed_letters:
        print("You've already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in chosen_word:
        print("Correct guess!\n")
        for i, letter in enumerate(chosen_word):
            if letter == guess:
                display_word[i] = guess
    else:
        tries -= 1
        print(f"Wrong guess. You have {tries} tries left.\n")

# Game result
if '_' not in display_word:
    print("🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("💀 Game Over! The word was:", chosen_word)
