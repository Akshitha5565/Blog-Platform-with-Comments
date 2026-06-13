# Rule-Based AI Chatbot
# Artificial Intelligence Project 1

print("================================")
print("🤖 Welcome to AI Chatbot")
print("Type 'exit' to stop chatting")
print("================================")


responses = {
    "hello": "Hi there! How can I help you?",
    "hi": "Hello! Nice to meet you.",
    "hey": "Hey! How are you?",
    "how are you": "I am fine. Thanks for asking!",
    "your name": "I am RuleBot, your AI assistant.",
    "what is ai": "AI means Artificial Intelligence, making machines think smartly.",
    "help": "You can ask me basic questions.",
    "bye": "Goodbye! Have a nice day."
}


while True:

    # Taking user input
    user_input = input("\nYou: ")

    # Input Sanitization
    user_input = user_input.lower().strip()


    # Exit commands
    if user_input == "exit" or user_input == "quit":
        print("Bot: Chat ended. Goodbye 👋")
        break


    # Rule Based Response
    if user_input in responses:
        print("Bot:", responses[user_input])

    else:
        print("Bot: Sorry, I don't understand that yet.")