print("Welcome to My Chatbot!")

name = input("What is your name? ")
print("Nice to meet you, " + name)

while True:
    message = input("You: ").lower()

    if message == "hello":
        print("Bot: Hello! How are you?")

    elif message == "how are you":
        print("Bot: I am fine. Thank you!")

    elif message == "what is your name":
        print("Bot: I am your chatbot.")

    elif message == "bye":
        print("Bot: Goodbye! Have a nice day!")
        break

    else:
        print("Bot: Sorry, I don't understand.")