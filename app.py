import requests

print("🚀 Local LLM App (Ollama)")
print("Type 'exit' to quit")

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
    print("\nAI:", data["response"])
