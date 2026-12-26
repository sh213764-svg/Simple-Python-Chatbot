# AI-Based Simple Chatbot Using Python

def chatbot_response(message):
    message = message.lower().strip()

    if message in ["hi", "hello", "hey"]:
        return "Hello! How are you?"

    elif "your name" in message:
        return "I am your Python Chatbot."

    elif "how are you" in message:
        return "I am doing great! How are you?"

    elif "your age" in message:
        return "I am a chatbot, so I don't have an age."

    elif "what can you do" in message:
        return "I can answer simple questions and chat with you."

    elif "thank" in message:
        return "You're welcome!"

    elif "bye" in message:
        return "Goodbye! Have a nice day!"

    else:
        return "Sorry, I don't understand that question yet."


# Chatbot initialization
print("Welcome to AI Chatbot!")

name = input("Please enter your name: ").strip()
if not name:
    name="Friend"
print(f"Nice to meet you,{name}!")
print("you can start chatting with me.")
print("Type'bye'to exit.")
# Continuous conversation
while True:
    user_message = input("You: ").strip()

    if not user_message:
        print("Chatbot: Please enter a message.")
        continue

    if user_message.lower() == "exit":
        print("Chatbot: Goodbye! Have a nice day!")
        break

    response = chatbot_response(user_message)
    print("Chatbot:", response)