import ollama

while True:
    command = input("You: ")

    if command.lower() == "exit":
        break

    response = ollama.chat(
        model="qwen2.5-coder:7b",
        messages=[
            {"role":"user","content":command}
        ]
    )

    print("Agent X:", response["message"]["content"])