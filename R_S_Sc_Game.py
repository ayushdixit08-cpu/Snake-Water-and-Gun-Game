# Rock Paper and Scissors Game
import random

def game():
    computer_choose = random.randint(1,3)
    print("Welcome to rock paper and scissor game!")
    print("Choose any option: (i) (r)ock (ii) (s)cissor and (iii) (p)aper ")

# What the users choose
    user_choose = input("Enter your choice: ").lower()
    user_choose_dict = {
        "r" : 1,
        "s" : 2,
        "p" : 3    
    }
# Dictionary to reverse the numbers to string

    reverse_dict = {
        1 : "Rock",
        2 : "Scissor",
        3 : "Paper"
    }

    user_choose = user_choose_dict[user_choose]
    print(f"User Chooses: {reverse_dict[user_choose]}") # Print what user chooses
    print(f"Computer Chooses: {reverse_dict[computer_choose]}") # Print what computer chooses

    if (user_choose == computer_choose):
        print("Draw!")
    elif (user_choose == 1 and computer_choose == 2) or (user_choose == 2 and computer_choose == 3) or (user_choose == 3 and computer_choose == 1):
        print("You Win!")
    else:
        print("You Loss!")
game()