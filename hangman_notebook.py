import random

def choose_word(word_list):
    # Pick a random word from the list and return it in uppercase
    return random.choice(word_list).upper()

def display_board(missed_letters, correct_letters, secret_word):
    print("\nMissed letters:", " ".join(missed_letters) if missed_letters else "None")
    print("Guesses remaining:", 7 - len(missed_letters))

    display_word = ""
    for letter in secret_word:
        if letter in correct_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word: " + display_word.strip())

def get_guess(already_guessed):
    while True:
        guess = input("Guess a letter: ").upper()
        if len(guess) != 1:
            print("Please enter a single letter.")
        elif not guess.isalpha():
            print("Please enter a valid letter (A-Z).")
        elif guess in already_guessed:
            print("You already guessed that letter. Try again.")
        else:
            return guess

def check_game_over(correct_letters, missed_letters, secret_word):
    # HANGMAN has 7 letters, so 7 wrong guesses are allowed before losing
    if len(missed_letters) == 7:
        print(f"\nYou lost! You had {len(missed_letters)} missed guesses.")
        print(f"The secret word was: {secret_word}")
        return True

    if all(letter in correct_letters for letter in secret_word):
        print(f"\nCongratulations! You guessed the word: {secret_word}")
        return True

    return False

def play_again():
    return input("\nDo you want to play again? (yes or no): ").lower().startswith('y')

def play():
    word_list = ["python", "jupyter", "programming", "function", "Analytics",
                 "Explore", "Generative", "Infinite", "Network", "Foundation"]
    # Feel free to add more words in the above list
    secret_word = choose_word(word_list)
    missed_letters = []
    correct_letters = []

    while True:
        display_board(missed_letters, correct_letters, secret_word)

        guess = get_guess(missed_letters + correct_letters)

        if guess in secret_word:
            correct_letters.append(guess)
        else:
            missed_letters.append(guess)

        game_over = check_game_over(correct_letters, missed_letters, secret_word)

        if game_over:
            if play_again():
                missed_letters = []
                correct_letters = []
                secret_word = choose_word(word_list)
            else:
                break

if __name__ == "__main__":
    play()
