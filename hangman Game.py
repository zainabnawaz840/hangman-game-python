import random

list1 = ["ahmad", "carrot", "apple", "movie"]
word = random.choice(list1)
life = 6

word = list(word)
word1 = ["_"] * len(word)

print("Guess the word:", " ".join(word1))

while life > 0:
    letter = input("Guess a letter: ")

    if letter in word:
        found = False
        for index, let in enumerate(word):
            if letter == let:
                word1[index] = let
                found = True
        print("Correct guess!")
    else:
        life -= 1
        print(f"Wrong guess! Lives left: {life}")

    print("Current word:", " ".join(word1))

    if "_" not in word1:
        print("🎉 You guessed the word! You win!")
        break
else:
    print("💀 You lost! The word was:", "".join(word))
