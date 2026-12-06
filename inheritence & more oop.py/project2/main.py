#THE PERFECT GUESS GAME

import random
n=random.randint(1,100)

a=-1
guesses = 1
while(a!=n):
    a=int(input("enter the number: "))
    if(a>n):
        print("please enter lower number")
        guesses +=1 
    elif(a<n):
        print("please enter higher number") 
        guesses +=1 
       
        
print(f"you have guessed the number,{n} correctly in {guesses} attempt") 



       