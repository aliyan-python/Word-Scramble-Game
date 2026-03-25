# Word Scramble Game
# Objective: Unscramble the given jumbled word correctly within limited attempts to win the game.

import random

words = ["apple", "lamp", "pizza", "burger", "chair"]

word = random.choice(words)

scrambled = ''.join(random.sample(word, len(word)))

print("Unscramble the word!")
print("Scrambled word:", scrambled)

attempts = 6

while attempts > 0:
    guess = input("Your guess: ").lower()

    if guess == word:
        print("Correct! You win!")
        break
    else:
        attempts -= 1
        print(f"Wrong! Attempts left: {attempts}")

if attempts == 0:
    print("Game Over!")
    print("The correct word was:", word)
