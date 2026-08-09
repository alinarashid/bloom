import random
from words import words_data


# ===== HELPER FUNCTIONS =====
def select_category():
    print("Select a category:")
    categories = list(words_data.keys())
    for i, category in enumerate(categories, 1):
        print(f"{i}. {category.capitalize()}")
    while True:
        try:
            choice = input("Enter the number of your choice: ")
            return categories[int(choice) - 1]
        except (ValueError, IndexError):
            print("Invalid choice. Please try again.")


def select_difficulty():
    print("Select a difficulty level:")
    difficulties = ["easy", "medium", "hard"]
    for i, difficulty in enumerate(difficulties, 1):
        print(f"{i}. {difficulty.capitalize()}")
    while True:
        try:
            choice = input("Enter the number of your choice: ")
            return difficulties[int(choice) - 1]
        except (ValueError, IndexError):
            print("Invalid choice. Please try again.")


def display_word(guessed_letters, secret_word):
    display = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    return display


def is_word_complete(guessed_letters, secret_word):
    for letter in secret_word:
        if letter not in guessed_letters:
            return False
    return True


def is_game_over(attempts_remaining):
    return attempts_remaining <= 0


# ===== GAME SETUP =====
difficulty_attempts = {
    "easy": 10,
    "medium": 6,
    "hard": 3
}

play_game = True

while play_game:
    # Select category and difficulty
    selected_category = select_category()
    selected_difficulty = select_difficulty()

    # Set up game state
    attempts_remaining = difficulty_attempts[selected_difficulty]
    category_words = words_data[selected_category]
    secret_word = random.choice(list(category_words.keys())).lower()
    word_hint = category_words[secret_word]
    guessed_letters = set()
    hint_used = False

    # ===== GAME LOOP =====
    while True:
        print(display_word(guessed_letters, secret_word))

        if hint_used:
            message = "Guess a letter (Hint used): "
        else:
            message = "Guess a letter or type 'hint' for a hint: "
        guess = input(message).lower()

        # Handle hint
        if guess == "hint":
            if not hint_used:
                print(f"Hint: {word_hint}")
                hint_used = True
            else:
                print("You have already used your hint.")
            continue

        # Validate input
        if not guess.isalpha():
            print("Please enter a valid letter.")
            continue
        elif len(guess) != 1:
            print("Please enter a single letter.")
            continue

        # Check if already guessed
        if guess in guessed_letters:
            print("You already guessed that letter.")
        else:
            guessed_letters.add(guess)
            if guess not in secret_word:
                attempts_remaining -= 1
                print(f"Incorrect guess. Attempts remaining: {attempts_remaining}")
            else:
                print("Correct guess!")

        # Check win/lose
        if is_word_complete(guessed_letters, secret_word):
            print(f"Congratulations! You've guessed the word: {secret_word}")
            break
        if is_game_over(attempts_remaining):
            print(f"Game over! The secret word was: {secret_word}")
            break

    # ===== REPLAY =====
    replay = input("\nPlay again? (yes/no): ").lower()
    if replay != "yes":
        play_game = False
        print("Thanks for playing! 🌸")