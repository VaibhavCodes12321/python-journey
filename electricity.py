unit=input("enter the unit consumed")
try:
    unit=int(unit)
    if 0<=unit<=100:
        print(f"your bill is {unit*5.5}")
    elif 101<=unit<=300:
        print(f"your bill is {550+(unit-100)*6.5}")
    elif unit>=301:
        print(f"your bill is {1850+(unit-300)*7.5}")
except ValueError:
    print("invalid entry, enter only in positive integer")