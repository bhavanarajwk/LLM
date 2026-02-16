import requests
import json
import os

FILE_NAME = "chat_history.json"

print("🚀 Local LLM App (Ollama)")
print("Type 'exit' to quit")

# Load existing chat history if file exists
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        chat_history = json.load(file)
else:
    chat_history = []

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye 👋")
        break

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "phi",
            "prompt": user_input,
            "stream": False
        }
    )

    data = response.json()
    ai_response = data["response"]

    print("\nAI:", ai_response)

    # Save prompt + response
    chat_entry = {
        "prompt": user_input,
        "response": ai_response
    }

    chat_history.append(chat_entry)

    # Write to JSON file
    with open(FILE_NAME, "w") as file:
        json.dump(chat_history, file, indent=4)
