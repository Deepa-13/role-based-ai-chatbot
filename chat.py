import ollama

# Roles (System Prompts)
roles = {
    "1": "You are a helpful Python tutor.",
    "2": "You are a friendly fitness coach.",
    "3": "You are a knowledgeable travel guide."
}

def choose_role():
    print("\nChoose a role:")
    for key, value in roles.items():
        print(f"{key}. {value}")
    
    choice = input("Enter choice: ")
    return roles.get(choice, roles["1"])


def chat():
    system_prompt = choose_role()
    
    messages = [
        {"role": "system", "content": system_prompt}
    ]

    print("\nType 'switch' to change role, 'quit' to exit.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        if user_input.lower() == "switch":
            system_prompt = choose_role()
            messages = [{"role": "system", "content": system_prompt}]
            continue

        messages.append({"role": "user", "content": user_input})

        response = ollama.chat(
            model="qwen2.5:1.5b",
            messages=messages
        )

        reply = response["message"]["content"]
        print("AI:", reply)

        messages.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    chat()