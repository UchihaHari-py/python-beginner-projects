#number guessing game with python
import random

print("🎲 Gusnum game")
print("1.start\n2.exit")
#random number 1-100
def secnum():
    secval=random.randint(1,100)
    return secval


while True:
    userval=input("Enter game start or exit: ").strip().lower()
    if userval=="exit" or userval=="2":
        print("bye!,see you later")
        break
    elif userval=="start" or userval=="1":
        token=secnum()
        count=0
        while True:
            try:
                usernum=int(input("Enter guess the number: "))
                if usernum==token:
                    count+=1
                    print(f"Congrats 🎊! You guessed {token} in {count} attempts.") 
                    count=0
                    break
                elif usernum<token and 1<=usernum<=100:
                    print("Big Number gussing!")
                    count+=1
                elif usernum>token and 1<=usernum<=100:
                    print("Small number gussing!")
                    count+=1
                else:
                    print("★guess numbes 1-100.")
            except ValueError:
                print("valid for only numbers")
    else:
        print("valid for (1,start or 2,exit)")
