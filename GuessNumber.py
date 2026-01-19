from random import randint
print("\n\t\t\t\tGuess the number game")
print("guess the number which exists between 1 to 100. You only get 10 chances to guess the number.")
count=0
key=randint(1,100)
while 1:
    try:
        while count<10 :
            sample=int(input("Enter your guess: "))
            if sample<101 and sample>0 :
                if sample>key:
                    print("Guess is too High!")
                elif sample<key:
                    print("Guess is too Low!")
                elif sample==key:
                    print("Number is found! The  number is ",key)
                    flag=1
                    break
                count=count+1
            else:
                print("Enter the numbers strictly in between 1 and 100!")
            print("guessing count: ",count,"\n")
        if flag==0:
            print("You have used all your guesses, but you didnt get it right! The number was: ",key)
            print("Better luck next time man!")
            exit()
        elif flag==1:
            print("You only took ",count+1," turns to guess the number")
            exit()
        print("If you want to play again, Run the program againnn ")
    except ValueError:
        print("Number matrame enter cheyyandi user garu, Vigyna pradarsana oddu.")
    except KeyboardInterrupt:
        print("\nThanks for trying the game, Hope you'd complete the game next time you play it!")
        exit()