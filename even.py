number=input("please enter the number ")
try:
    number=int(number)

    if number%2==0:
        print("you entered an even number")
    else:
        print("you entered an odd number")
except ValueError:
    print("invalid entry!!, enter only integer")