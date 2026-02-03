# Simple Rule-Based Chatbot

def get_bot_response(user_input):
    """Get chatbot response based on user input"""
    user_input = user_input.lower()
    
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hi!"
    elif "how are you" in user_input:
        return "I'm fine, thanks!"
    elif "what is your name" in user_input or "who are you" in user_input:
        return "I'm a simple chatbot!"
    elif "help" in user_input:
        return "I can chat with you! Try greetings or ask questions."
    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome!"
    elif "good morning" in user_input:
        return "Good morning! How are you today?"
    elif "weather" in user_input:
        return "I can't check weather, but I hope it's nice!"
    elif "joke" in user_input:
        return "Why don't programmers like nature? It has too many bugs!"
    elif "bye" in user_input or "goodbye" in user_input:
        return "Goodbye!"
    else:
        return "I don't understand. Try saying hello, asking how I am, or goodbye!"

def run_chatbot():
    """Main chatbot function"""
    print("Chatbot: Hello! I'm a simple chatbot.")
    print("Chatbot: Try saying hello, asking questions, or say goodbye!")
    print("Chatbot: Type 'quit' to exit.\n")
    
    while True:
        user_input = input("You: ")
        
        if user_input.lower() == "quit":
            print("Chatbot: Thanks for chatting! Goodbye!")
            break
        
        response = get_bot_response(user_input)
        print(f"Chatbot: {response}")

if __name__ == "__main__":
    run_chatbot()