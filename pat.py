import random 

target=random.randint(1,100) 

while True:
    userChoice=input()

    if userChoice == "Q":
        break 

    userChoice=int(userChoice) 

    if userChoice == target:
        print("Suceess") 

    elif userChoice < target:
        print("your number was too small:take a bigger guess...")
    
    elif userChoice > target:
        print("your number was too big : take a smaller guess...")

print("----GAME OVER----")
