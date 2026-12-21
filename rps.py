player1 = input("Player1? ")
player2 = input("Player2? ")

# Input Validation
# Allowed inputs are "rock", "paper", and "scissors"
if player1 != "rock" and \
player1 != "paper" and \
player1 != "scissors":
    print("This is not a valid object selection")

if player2 != "rock" and \
player2 != "paper" and \
player2 != "scissors":
    print("This is not a valid object selection")

# Game Logic
if player1 == player2:
    print("It's a tie.")
elif player1 == "rock" and player2 == "paper":
    print("Player 2 wins.")
elif player1 == "rock" and player2 == "scissors":
    print("Player 1 wins.")
elif player1 == "paper" and player2 == "rock":
    print("Player 1 wins.")
elif player1 == "paper" and player2 == "scissors":
    print("Player 2 wins.")
elif player1 == "scissors" and player2 == "rock":
    print("Player 2 wins.")
elif player1 == "scissors" and player2 == "paper":
    print("Player 1 wins.")