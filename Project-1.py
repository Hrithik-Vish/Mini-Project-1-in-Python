# This project is a game of rock paper and scissor
import random

def game():
    computer = random.choice([0,1,2])
    # u_score = 0
    # c_score = 0
    # u_main_score = 0
    # c_main_score = 0
    n = input('Enter your choice [R:Rock, P:Paper, S:Scissor] :- ')

    values = {
        "r": 0,
        "p": 1,
        "s": 2
    }
    rev_values = {
        0:"Rock",
        1:"Paper",
        2:"Scissor"
    }
    user = values.get(n)

    print(f'You selected: {rev_values.get(user)} -- Computer selected: {rev_values.get(computer)}')

    # the following is a bigger but more readable code.....
    if user == computer:
        print("It's a DRAW")
    elif user ==  0 and computer == 1:
        print("Computer wins")
    elif user ==  0 and computer == 2:
        print("User wins")
    elif user ==  1 and computer == 0:
        print("User wins")
    elif user ==  2 and computer == 0:
        print("Computer wins")
    elif user ==  1 and computer == 2:
        print("Computer wins")
    elif user ==  2 and computer == 1:
        print("User wins")
    else:
        print("Something went wrong")

    # u_main_score += u_score
    # c_main_score += c_score
    # print(f'User Score: {u_score} -- Computer Score: {c_score}')
        
    # # the following is a smaller but not that readable code.....
    # if user - computer == (1 or -2):
    #     print("User wins")
    # else:
    #     print("Computer wins")
    return 0

x = input("Enter the number of rounds you want to play: ")
for i in range(int(x)):
    print(f'Round: {i+1}')
    game()

print("\nGame Over")




