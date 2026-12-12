import random

def game_win(user, computer):
    if user == computer:
        return None

    # Snake vs Water-
    if user == "s" and computer == "w":
        return True
    if user == "w" and computer == "s":
        return False
    
    # Water vs Gun-
    if user == "w" and computer == "g":
        return True
    if user == "g" and computer == "w":
        return False
    
    # Gun vs Snake-
    if user == "g" and computer == "s":
        return True
    if user == "s" and computer == "g":
        return False


random_no = random.randint(1, 3)

print("Computer's turn: Snake(s), Water(w), Gun(g) :")
if random_no == 1:
    computer = "s"
elif random_no == 2:
    computer = "w"
else:
    computer = "g"


user = input("Your turn: Snake(s), Water(w), Gun(g) :").lower()

result = game_win(user, computer)       # returns True if you win, False for lose, None for draw

print(f"\nYou Choose: {user}")
print(f"\nComputer Choose: {computer}")

if result is None:
    print("\nIts a draw!")
elif(result):
    print("\nYou win!")
else:
    print("\nYou lose!")