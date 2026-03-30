import random
import time

categories = {
    "Animals": ["tiger", "elephant", "giraffe", "kangaroo"],
    "Tech": ["python", "computer", "keyboard", "internet"],
    "Movies": ["inception", "avatar", "gladiator", "matrix"]
}

def choose_word():
    category = random.choice(list(categories.keys()))
    word = random.choice(categories[category])
    return word, category

def display_word(guessed, word):
    return " ".join([letter if letter in guessed else "_" for letter in word])

def get_attempts(level):
    if level == "easy":
        return 8
    elif level == "medium":
        return 6
    else:
        return 4

def play_hangman():
    word, category = choose_word()
    guessed_letters = set()
    hint_used = False
    score = 0

    print("\n HANGMAN GAME")
    level = input("Choose difficulty (easy/medium/hard): ").lower()
    attempts = get_attempts(level)
    print("Category:", category)

    while attempts > 0:
        print("\nWord:", display_word(guessed_letters, word))
        print("Attempts left:", attempts)
        print("Guessed:", ", ".join(sorted(guessed_letters)) if guessed_letters else "None")

        choice = input("Enter letter or type 'hint': ").lower()

        if choice == "hint":
            if not hint_used:
                hint_letter = random.choice([l for l in word if l not in guessed_letters])
                print(" Hint: The word contains letter:", hint_letter)
                hint_used = True
                attempts -= 1  # penalty for hint
            else:
                print(" Hint already used!")
            continue

        if len(choice) != 1 or not choice.isalpha():
            print(" Enter a single valid letter!")
            continue

        if choice in guessed_letters:
            print(" Already guessed!")
            continue

        guessed_letters.add(choice)

        if choice not in word:
            attempts -= 1
            print("❌ Wrong guess!")
        else:
            print("✅ Correct!")

        if all(letter in guessed_letters for letter in word):
            score += attempts * 10
            print("\n You WON! Word was:", word)
            print("⭐ Score gained:", score)
            return score

    print("\n You LOST! Word was:", word)
    return 0

def main_hangman():
    total_score = 0
    while True:
        total_score += play_hangman()
        again = input("\nPlay again? (yes/no): ").lower()
        if again != "yes":
            print("\n Final Score:", total_score)
            print(" Thanks for playing Hangman!")
            break

main_hangman()