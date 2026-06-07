import random

print("=" * 50)
print("🎮 WELCOME TO ROCK - PAPER - SCISSORS 🎮")
print("=" * 50)
print("Rules:")
print("🪨 Rock beats Scissors")
print("✂️ Scissors beats Paper")
print("📄 Paper beats Rock")
print()

user_score = 0
computer_score = 0

choices = ["rock", "paper", "scissors"]

while True:
    user_choice = input("Enter Rock, Paper, or Scissors: ").lower()

    if user_choice not in choices:
        print("❌ Invalid choice! Please try again.\n")
        continue

    computer_choice = random.choice(choices)

    print(f"\n👤 You chose      : {user_choice.capitalize()}")
    print(f"💻 Computer chose : {computer_choice.capitalize()}")

    # Game Logic
    if user_choice == computer_choice:
        print("🤝 It's a Tie!")
    elif (
        (user_choice == "rock" and computer_choice == "scissors")
        or (user_choice == "paper" and computer_choice == "rock")
        or (user_choice == "scissors" and computer_choice == "paper")
    ):
        print("🎉 You Win!")
        user_score += 1
    else:
        print("😢 Computer Wins!")
        computer_score += 1

    # Score Display
    print("\n📊 SCOREBOARD")
    print("-" * 20)
    print(f"👤 Your Score     : {user_score}")
    print(f"💻 Computer Score : {computer_score}")

    # Play Again
    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("\n🏆 FINAL SCORE")
        print(f"👤 You      : {user_score}")
        print(f"💻 Computer : {computer_score}")

        if user_score > computer_score:
            print("🎉 Congratulations! You are the Overall Winner!")
        elif computer_score > user_score:
            print("💻 Computer is the Overall Winner!")
        else:
            print("🤝 Match Draw!")

        print("\nThank you for playing! ❤️")
        break