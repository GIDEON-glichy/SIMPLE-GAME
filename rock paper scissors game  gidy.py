import random



def get_choices():
    player_choice = input("enter a choice (rock,paper,scissors):")
    options=["rock","paper","scissors"]
    computer_choice=random.choice( options)
    # For testing purposes, you can uncomment the next line to fix the computer's choice
    
    choices={"player":player_choice, "computer":computer_choice}
    return choices
def  check_win(player,computer):
    print( f"you chose{player},computer chose{computer}")
    if  player==computer:
        return "it's a tie"
    elif player == "rock":
        if computer == "scissors":
            return "rock crushes scissors you win!"
        else:
            return "paper covers rock you lose!"
    elif player == "paper":
        if computer == "rock":
            return "paper covers rock you win!"
        else:
            return "scissors cut paper you lose!"
    elif player == "scissors":
        if computer == "paper":
            return "scissors cut paper you win!"
        else:
            return "rock crushes scissors you lose!"
choices = get_choices()
result = check_win(choices["player"], choices["computer"])
print(result)
    
    
    


