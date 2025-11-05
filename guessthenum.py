import random

x=random.randint(1,10)
print("NUMBER GUESSING GAME")
print("only 5 choices")
n=5
h=0
print("range is from:1-10")
for i in range(n):
    a=int(input("Enter your number "))
    if(a>x):
        print("number is high")
        print("number between: 1 - ",a)
        h=0
    elif(a<x):
        print("number is less")
        print("number between: ",a,"- 10")
        h=0
    else:
        print("YES u guessed it")
        h=0
        break
print("the number is: ",x)
