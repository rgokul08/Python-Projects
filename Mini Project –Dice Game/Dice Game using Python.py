import random
import time

def roll_dice():
    return random.randint(1, 6), random.randint(1, 6)

def print_roll(name, roll):
    print(f"{name} rolled: {roll[0]} + {roll[1]} = {sum(roll)}")

def play_dice():
    player_score = 0
    computer_score = 0
    win_streak = 0

    rounds = int(input("Enter number of rounds: "))

    for i in range(1, rounds + 1):
        input(f"\n Press Enter to roll (Round {i})...")
        print("Rolling...", end="")
        for _ in range(3):
            print(".", end="", flush=True)
            time.sleep(0.5)
        print()

        player_roll = roll_dice()
        computer_roll = roll_dice()

        print_roll("You", player_roll)
        print_roll("Computer", computer_roll)

        if sum(player_roll) > sum(computer_roll):
            print("✅ You win this round!")
            player_score += 1
            win_streak += 1
        elif sum(player_roll) < sum(computer_roll):
            print("❌ Computer wins this round!")
            computer_score += 1
            win_streak = 0
        else:
            print(" It's a tie!")
            win_streak = 0

        print(f" Current Win Streak: {win_streak}")

    print("\n FINAL SCORE")
    print("You:", player_score)
    print("Computer:", computer_score)

    if player_score > computer_score:
        print(" You WON the game!")
    elif player_score < computer_score:
        print(" Computer WON the game!")
    else:
        print(" It's a DRAW!")

def main_dice():
    while True:
        play_dice()
        again = input("\nPlay again? (yes/no): ").lower()
        if again != "yes":
            print(" Thanks for playing Dice Game!")
            break

main_dice()