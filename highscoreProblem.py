import random

def game():
    print("you are playing this game..")
    score=random.randint(1,62)
    
    # fetch the highscore
    
    with open("highscore.txt") as f:
        highscore=f.read().strip()
        if(highscore!=""):
            highscore=int(highscore)
        else:
            highscore=0
            
    print(f"your score: {score}")  
    if(score > highscore):
        #write this highscore to the file
        with open("highscore.txt","w") as f:
            f.write(str(score))  
            
    return score

game()        