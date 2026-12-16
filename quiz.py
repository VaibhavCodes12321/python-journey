import json

with open("questions.json", "r", encoding="utf-8") as f:
    questions = json.load(f)
score=0
for q in questions:
    reply=input(q["question"]+" ")
    reply=reply.lower()
    if reply==q["answer"]:
        print("Correct")
        score+=1
    else:
        print("incorrect")
print (f"your score is {score}/{len(questions)}")
