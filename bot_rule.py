
print("Bot: Hello! I am a simple chatbot.")
print("Bot: Type 'bye' to exit.")

while True:
    message = input("You: ").lower().strip()

    if message == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    elif "hello" in message or message == "hi":
        print("Bot: Hi! How can I help you?")

    elif "how are you" in message:
        print("Bot: I am fine. Thank you!")

    elif "your name" in message:
        print("Bot: I am a simple chatbot.")

    elif "what is ai" in message:
        print("Bot: AI stands for Artificial Intelligence.")

    else:
        print("Bot: Sorry, I do not understand.")
