import anthropic
client= anthropic.Anthropic()
prompt = """UPPSC prelims level ke 2 sawaal banao, indian polity par english me.
Har jawab ek ya do shabd ka ho, aur lowercase mein ho.
Output sirf JSON list mein do, aur kuch nahi likhna, koi explanation nahi.
Format bilkul aisa ho:
[{"question": "...", "answer": "..."}]"""
message= client.messages.create(
     model="claude-haiku-5-5",
    max_tokens=800,
    messages=[{"role": "user", "content": prompt}],
)
jawab = ""
for block in message.content:
    if block.type == "text":
        jawab = jawab + block.text
import json

questions = json.loads(jawab)

with open("questions.json", "w", encoding="utf-8") as f:
    json.dump(questions, f, ensure_ascii=False, indent=2)

print("✅ नए सवाल questions.json में save हो गए!")