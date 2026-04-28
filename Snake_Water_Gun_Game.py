'''
0 for Rock
1 for Paper
2 for Scissor

'''
import random
us= 0
cs = 0
l1 = ["Stone","Paper","Scissor"]
for i in range(3):
    user = int(input("Enter your Choice\n0. For Rock\n1. For Paper\n2. For Scissor\n"))
    comp = random.randint(0,2)
    print(f"_____Round - {i+1}_____\n")
    if (user == 0 and comp == 1):
        print(f"User chooses : {l1[user]}\nComputer chooses : {l1[comp]}")
        print("Computer Wins")
        cs+=1
    elif(user == 1 and comp == 2):
        print(f"User chooses : {l1[user]}\nComputer chooses : {l1[comp]}")
        print("Computer Wins")
        cs+=1
    elif(user == 2 and comp == 0):
        print(f"User chooses : {l1[user]}\nComputer chooses : {l1[comp]}")
        print("Computer Wins")
        cs+=1
    elif (comp == 1 and user == 2):
        print(f"User chooses : {l1[user]}\nComputer chooses : {l1[comp]}")
        print("User Wins")
        us+=1
    elif(comp == 2 and user == 0):
        print(f"User chooses : {l1[user]}\nComputer chooses : {l1[comp]}")
        print("User Wins")
        us+=1
    elif(comp == 0 and user == 1):
        print(f"User chooses : {l1[user]}\nComputer chooses : {l1[comp]}")
        print("User Wins")
        us+=1
    elif(comp == user):
        print(f"User chooses : {l1[user]}\nComputer chooses : {l1[comp]}")
        print("Match Draw")
    else:
        print("Wrong Choice Entered, Enter the correct choice\n")
print("_______FINAL SCORECARD_______")
print("\n")
print(f"Computer Score : {cs}")
print(f"User Score : {us}")
if(cs>us):
    print("COMPUTER WINS")
elif(us>cs):
    print("USER WINS")
else:
    print("MATCH DRAW")