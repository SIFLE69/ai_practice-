import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq


load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("api key not found")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-20b"
role = "user"
prompt = "write a 3 line note on abstraction in programming"

message = {
    "role": role,
    "content": prompt
}
messages = [message]

response = client.chat.completions.create(model=model, messages=messages)

print("-----------------------------------------")
print(response.choices[0].message.content)
print("-----------------------------------------")
