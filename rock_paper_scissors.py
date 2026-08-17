import random

# List of choices available in the game
choices = ["rock", "paper", "scissors"]

# Keep track of the player's and computer's scores
user_score = 0
computer_score = 0

print("🎮 ROCK PAPER SCISSORS")
print("First to 2 wins!")

# Keep playing until either the player or computer reaches 2 wins
while user_score < 2 and computer_score < 2:

    # Ask the player for their choice
    user = input("\nEnter rock, paper, or scissors: ").lower()

    # Check whether the player's input is valid
    if user not in choices:
        print("❌ Invalid choice! Try again.")
        continue

    # Computer randomly selects rock, paper, or scissors
    computer = random.choice(choices)

    print("You chose:", user)
    print("Computer chose:", computer)

    # If both choices are the same, nobody gets a point
    if user == computer:
        print("🤝 It's a tie!")

    # Check all situations where the player wins
    elif (
        (user == "rock" and computer == "scissors")
        or (user == "paper" and computer == "rock")
        or (user == "scissors" and computer == "paper")
    ):
        print("🎉 You win this round!")
        user_score += 1

    # If it isn't a tie or player win, computer wins
    else:
        print("🤖 Computer wins this round!")
        computer_score += 1

    # Display the current score after every round
    print(f"Score → You: {user_score} | Computer: {computer_score}")


# The loop ends when someone reaches 2 points
print("\n🏆 GAME OVER!")

if user_score == 2:
    print("🎉 Congratulations! You won!")
else:
    print("🤖 Computer won!")