import random
options = ["Rock", "Paper", "Scissors"]

print("Choose your option:")
print("1 for Rock")
print("2 for Paper")
print("3 for Scissors")
playerchoice = int(input("Enter 1, 2, or 3: "))
if playerchoice == 1:
    print("your choice: Rock ")
elif playerchoice == 2:
    print("your choice: Paper ")    
elif playerchoice ==3:
    print("your choice: Scissor ")
else:
    print("Invalid")  

computerchoice = random.choice(options)
print("computer choice : ",computerchoice)

if playerchoice == computerchoice:
    print("It's a tie!")
elif (playerchoice== "Rock" and computerchoice == "Scissors") or \
     (playerchoice == "Paper" and computerchoice == "Rock") or \
     (playerchoice == "Scissors" and computerchoice == "Paper"):
    print(" You win! ")
else:
    print(" You lose! ")
