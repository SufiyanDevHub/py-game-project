# """
# gun = 0
# water= -1
# snake = 1

# """"
import random

computer = random.choice([0,-1,1])

youstr = input("Enter your choice: ")
youDict = {"g":0,"s":1,"w":-1}
reverseDict = {1:"Snake",-1:"Water",0:"Gun"}

you = youDict[youstr]

print(f"You chose {reverseDict[you]}.\nComputer chose {reverseDict[computer]}.")

if (reverseDict[you]==reverseDict[computer]):
    print("Its a draw!")

else:
    if computer == 1 and you == 0:
        print("You Win!")
    elif computer == 1 and you == -1:
        print("You lose!")
    elif computer == -1 and you == 0:
        print("You lose!")
    elif computer == -1 and you == 1:
        print("You win!")
    elif computer == 0 and you == -1:
        print("You win!")
    elif computer == 0 and you == 1:
        print("You lose!")

    else:
        print("Something went wrong")