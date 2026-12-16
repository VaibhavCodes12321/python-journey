user_year= input("Enter your birth year? ")
user_city= input("Enter your city? ")
try:
    user_year= int(user_year)
    exact_age= 2026-user_year
    if exact_age>=18:
        print(f"your age is {exact_age} and you are eligible voter by your age")
        if user_city=="prayagraj":
            print(f"your voting city is same as mine!!")
        else:
            print("we are different in city")    
    else:
        print(f"your age is {exact_age} and you are not eligible for voting rights") 

except ValueError:
    print("seems like error")