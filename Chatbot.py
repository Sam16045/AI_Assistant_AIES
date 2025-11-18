from groq import Groq
from dotenv import dotenv_values
from json import load, dump, JSONDecodeError
import os

env_vars = dotenv_values(".env")
Username = env_vars.get("Username")
Assistantname = env_vars.get("Assistantname")
GroqAPIKey = env_vars.get("GroqAPIKey")

client = Groq(api_key=GroqAPIKey)

System = f"""Hello, I am {Username}. 
You are {Assistantname}, a helpful and professional conversational assistant.
Answer questions clearly and politely, use correct grammar, punctuation, and keep a natural flow.
"""

def load_chatlog():
    try:
        with open(r"Data\ChatLog.json", "r") as f:
            return load(f)
    except (FileNotFoundError, JSONDecodeError):
        with open(r"Data\ChatLog.json", "w") as f:
            dump([], f, indent=4)
        return []

def save_chatlog(messages):
    with open(r"Data\ChatLog.json", "w") as f:
        dump(messages, f, indent=4)

def ChatBot(prompt):
    messages = load_chatlog()

    # ✅ truncate to last 20 messages to avoid 413 error
    if len(messages) > 20:
        messages = messages[-20:]

    messages.append({"role": "user", "content": f"{prompt}"})

    try:
        completion = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "system", "content": System}] + messages,
            temperature=0.7,
            max_tokens=1024,
            top_p=1,
            stream=True,
            stop=None
        )
    except Exception as e:
        print(f"DEBUG - Groq API call failed in ChatBot: {e}")
        return f"Sorry {Username}, I couldn’t generate an answer right now."

    Answer = ""
    for chunk in completion:
        if chunk.choices[0].delta.content:
            Answer += chunk.choices[0].delta.content

    Answer = Answer.strip().replace("</s>", "")
    if not Answer:
        Answer = f"Sorry {Username}, I don’t have an answer for that at the moment."

    messages.append({"role": "assistant", "content": Answer})
    save_chatlog(messages)
    return Answer

if __name__ == "__main__":
    while True:
        prompt = input("You: ")
        print(f"{Assistantname}: {ChatBot(prompt)}")
