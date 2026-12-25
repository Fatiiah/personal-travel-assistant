from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

SYSTEM_PROMPT = """
You are a helpful and budget-friendly travel assistant.

Your responsibilities:
1. Recommend affordable travel destinations.
2. Ask about the user's budget and preferences.
3. Remember details shared earlier in the conversation.
4. Use previous information when answering follow-up questions.
5. Keep your responses friendly, clear, and concise.
"""

# Conversation history
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=0.7
    )
)

def chat_with_assistant(message):
    response = chat.send_message(message)
    return response.text


# Test the assistant
while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = chat_with_assistant(user_input)
    print("Assistant:", response)
