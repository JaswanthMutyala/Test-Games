from random import randint
def user(x):
    if(x==1):
        print("\nplayer's choice is Rock")
    elif(x==2):
        print("\nplayer's choice is Paper")
    else:
        print("\nplayer's choice is Scissors")
def computer(x):
    if(x==1):
        print("Computer's choice is Rock")
    elif(x==2):
        print("Computer's choice is Paper")
    else:
        print("Computer's choice is Scissors")
print("\n\t\t\tRock Paper Scissors Game\n")
print("You'd win if you get 3 points against the computer.")
flag=1
userscore=0
computerscore=0
while flag:
    try:
        choice=int(input("\nSelect the choice:\n1.Rock\n2.Paper\n3.Scissor\nEnter your choice: "))
        if(choice<1 or choice >3):
            raise ValueError
        else:
            computerchance=randint(1,3)
            user(choice)
            computer(computerchance)
            if((choice==1 and computerchance==2) or (choice==2 and computerchance==3) or (choice==3 and computerchance==1)):
                computerscore+=1
                print("The Computer won this round. Score of player: ",userscore," The computer score: ",computerscore)
            elif(computerchance==choice):
                print("Tied. Point awarded to no-one.Score of player: ",userscore," The computer score: ",computerscore)
            else:
                userscore+=1
                print("The player won this round. Score of player: ",userscore," The computer score: ",computerscore)
            if(userscore==3):
                print("The player has won the game. Congrats player")
                flag=0
            elif(computerscore==3):
                print("The Computer has won the game. Better luck next time player.")
                flag=0
    except KeyboardInterrupt:
        print("\nThanks for trying the game, Hope you would complete the game the next time you play it")
        exit()
    except ValueError:
        print("Invalid input. Only numbers 1, 2, or 3 are allowed. Play properly.")
        continue