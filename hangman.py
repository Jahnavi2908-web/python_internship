import random

words = ["python", "apple", "tiger", "book", "sun"]
word = random.choice(words)
guessed = ["_"] * len(word)
tried = []
wrong = 0

print("Welcome to Hangman!")
print(" ".join(guessed))

while wrong < 6 and "_" in guessed:
    guess = input("\nGuess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter one letter.")
        continue
    if guess in tried:
        print("Already tried!")
        continue

    tried.append(guess)

    if guess in word:
        for i, ch in enumerate(word):
            if ch == guess:
                guessed[i] = guess
        print("Correct!")
    else:
        wrong += 1
        print(f"Wrong! {6 - wrong} chances left.")

    print(" ".join(guessed))
    print("Tried:", ", ".join(tried))

if "_" not in guessed:
    print(f"\nYou won! Word was: {word}")
else:
    print(f"\nGame Over! Word was: {word}")