import random

target = random.randint(1, 100)


while True:
    userChoise = input("Guess the target b/w 1 to 100 or Quit(Q): ")
    if(userChoise == "Q"):
        break
    userChoise = int(userChoise)
    if(userChoise == target):
        print("Success : Correct guess !!")
        break
    elif(userChoise < target):
        print("your number was too small. take a big guess")
    else:
        print("your number was too big. take a small guess")
    
    
print("GAME OVER ....")