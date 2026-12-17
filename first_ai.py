import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    messages=[
        {"role": "user", "content": "Prayagraj ke baare mein 3 line mein batao."}
    ],
)

print(message.content[0].text)