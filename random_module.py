import random
mynum=random.randint(0,9)
print("I have a Number in my mind(0-9). can you guess it?")
while True:
    usernum=int(input("Enter Your Guess: "))
    if(mynum==usernum):
        print("Yes, you are right")
        break
    elif(mynum>usernum):
        print("My number is greater than the number you entered.Try Again",end="\n\n")
    else:
        print("My number is smaller than the number you entered.Try Again",end="\n\n")
