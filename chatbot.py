from openai import OpenAI

import os
from openai import OpenAI

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)
history = []

print("Chatbot started. Type exit to quit.")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    history.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history
    )

    reply = response.choices[0].message.content

    print("\nBot:", reply, "\n")

    history.append({
        "role": "assistant",
        "content": reply
    })