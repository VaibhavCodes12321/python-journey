import anthropic
client= anthropic.Anthropic()
baatcheet=[]
print("chatbot is ready,type bye to end conversation.\n")
while True:
    sawal = input("aap : ")
    if sawal.strip().lower()=="bye":
        print("fir milenge!")
        break
    baatcheet.append({"role": "user", "content": sawal})
    message = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        messages=baatcheet,
    )
    jawab= ""
    for block in message.content:
       if block.type=="text":
            jawab=jawab+block.text
    print(f"Claude: {jawab}")
    baatcheet.append({"role": "assistant", "content": jawab})