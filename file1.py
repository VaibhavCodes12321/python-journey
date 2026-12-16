from datetime import date
aaj= date.today()
entry= input("what do you learn today?")
with open("diary.txt", "a") as f:
    f.write(f"\n{aaj} : {entry}")
with open("diary.txt", "r") as f1:
    content= f1.read()
print(content)