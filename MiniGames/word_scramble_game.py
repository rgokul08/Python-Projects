
import random

def word_scramble_game():
    words = {
        "python": "Popular programming language",
        "keyboard": "Input device used for typing",
        "galaxy": "Massive system of stars",
        "guitar": "Musical instrument with strings",
        "football": "Sport played with goalposts",
        "ocean": "Large body of salt water",
        "planet": "Orbits a star",
        "science": "Study of the natural world"
    }

    print("🧩 Welcome to the Word Scramble Game!")
    player_name = input("Enter your name: ")
    
    score = 0
    play_again = True

    while play_again:
        word, hint = random.choice(list(words.items()))
        scrambled = ''.join(random.sample(word, len(word)))
        
        attempts = 3
        hint_used = False
        
        print("\n🔀 Scrambled Word:", scrambled)
        
        while attempts > 0:
            print(f"\nAttempts left: {attempts}")
            guess = input("Your guess (or type 'hint'): ").lower()
            
            if guess == "hint":
                if not hint_used:
                    print("💡 Hint:", hint)
                    hint_used = True
                else:
                    print("⚠ Hint already used!")
                continue
            
            if guess == word:
                print("🎉 Correct! You guessed the word!")
                if hint_used:
                    score += 5
                else:
                    score += 10
                break
            else:
                print("❌ Wrong guess!")
                attempts -= 1
        
        if attempts == 0:
            print("😢 Game Over! The word was:", word)
        
        print("🏆 Current Score:", score)
        
        choice = input("\nDo you want to play again? (yes/no): ").lower()
        if choice != "yes":
            play_again = False

    print("\n🎯 Final Score for", player_name, ":", score)
    print("Thanks for playing!")

word_scramble_game()