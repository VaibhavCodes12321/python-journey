import random
magic_number=random.randint(1,100)
attempt=0
number=input("enter the number: ")
number=int(number)
while(number!=magic_number):
    print(f"try again, attempt = {attempt+1}")
    if number>magic_number:
        print("too high,come down")
    else :
        print("too low, go up")
    number=input("enter the number: ")
    number=int(number)
    attempt=attempt+1
       
print(f"You got the magic number!! at {attempt+1} attempt ")

    