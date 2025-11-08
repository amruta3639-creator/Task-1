import random

def hangman():
    words = ["Python","Java","SQL","PHP","HTML","CSS","JavaScript"]
    word = random.choice(words)
    guessed_letters = []
    attempts = 30

    print("--------------------------------------------------- Welcome To Hangman Game ---------------------------------------------------")
    print("_ " * len(word))

    while attempts > 0:
        guess = input("\nGuess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue
        
        if guess in guessed_letters:
            print("You've already guessed that letter.")
            continue
        
        guessed_letters.append(guess)

        if guess in word:
            print("✅ Correct guess!")
        else:
            attempts -= 1
            print(f"❌ Wrong guess! You have only {attempts} attempts left.")

       
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print(display_word.strip())

        
        if all(letter in guessed_letters for letter in word):
            print("\n🎉 Congratulations! You've guessed the word:", word)
            break
    else:
        print("\n😢 Sorry! You've run out of attempts. The word was:", word)


if __name__ == "__main__":
    hangman()
