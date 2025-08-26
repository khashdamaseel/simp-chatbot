def chatbot():
    print("Hello! I'm ChatBot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input == 'bye':
            print("ChatBot: Goodbye! Have a great day.")
            break
        elif 'hello' in user_input or 'hi' in user_input:
            print("ChatBot: Hello there! How can I help you?")
        elif 'how are you' in user_input:
            print("ChatBot: I'm just a program, but I'm doing great! Thanks!")
        elif 'your name' in user_input:
            print("ChatBot: I'm just a simple chatbot.")
        elif 'help' in user_input:
            print("ChatBot: Sure! I'm here to answer your basic questions.")
        else:
            print("ChatBot: Sorry, I didn't understand that.")

if __name__ == "__main__":
    chatbot()
