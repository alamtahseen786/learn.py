#ROCK,PAPER,SCISSORS GAME

'''1 for rock
-1 for paper
0 for scissor'''

import random
computer=random.randint(-1,1)
youstr=input("ENTER YOUR CHOICE: ")
youDict={"rock":1,"paper":-1,"scissors":0}
you=youDict[youstr]
reverseDict={1:"rock",-1:"paper",0:"scissors"}

print(f"you choose {reverseDict[you]}\n and computer choose {reverseDict[computer]}")

if(computer==you):
    print("draw")
else:    

    if (computer== -1 and you ==1):
        print("YOU WIN")
    elif (computer== 1 and you ==-1):
        print("computer WIN")
    elif (computer== 0 and you ==1):
        print("YOU WIN")  
    elif(computer== 1 and you ==0):
        print("computer WIN")   
    elif(computer== -1 and you ==0):
        print("YOU WIN")
    elif(computer== 0 and you ==-1):
        print("YOU WIN")
    else:
        print("something went wrong")