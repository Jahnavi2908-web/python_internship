print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "bye":
        print("Chatbot: Goodbye! Have a nice day.")
        break
    elif "hello" in user or "hi" in user:
        print("Chatbot: Hi there! How can I help you?")
    elif "how are you" in user:
        print("Chatbot: I am fine, thank you! How are you?")
    elif "your name" in user:
        print("Chatbot: I am a simple Python chatbot.")
    elif "python" in user:
        print("Chatbot: Python is a great programming language!")
    elif "thank" in user:
        print("Chatbot: You are welcome!")
    else:
        print("Chatbot: Sorry, I don't understand that.")