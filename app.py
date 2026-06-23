import ollama

def chat(prompt):
    response = ollama.chat(
        model="gemma3:1b",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user",   "content": prompt},
        ]
    )
    return response["message"]["content"]

# Test
print(chat("is weather in australia bearable or normal as compare to canada ?"))

# Interactive loop
print("\n--- Chat started. Type 'quit' to exit. ---\n")
while True:
    user_input = input("You: ")
    if user_input.lower() == "quit":
        break
    print(f"Gemma: {chat(user_input)}\n")