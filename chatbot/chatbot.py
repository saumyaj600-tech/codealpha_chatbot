# Simple Rule-Based Chatbot using if-elif, functions, loops, and input/output

def get_response(user_input):
    """Function to get chatbot response based on user input"""
    # Convert input to lowercase for easier matching
    user_input = user_input.lower()
    
    # Use if-elif statements to match user input
    if "hello" in user_input or "hi" in user_input or "hey" in user_input:
        return "Hi!"
    elif "how are you" in user_input or "how do you do" in user_input:
        return "I'm fine, thanks!"
    elif "what is your name" in user_input or "who are you" in user_input:
        return "I'm a simple chatbot!"
    elif "what can you do" in user_input or "help" in user_input:
        return "I can chat with you! Try greetings, ask how I am, or say goodbye."
    elif "thank you" in user_input or "thanks" in user_input:
        return "You're welcome!"
    elif "good morning" in user_input:
        return "Good morning! How are you today?"
    elif "good night" in user_input:
        return "Good night! Sleep well!"
    elif "weather" in user_input or "sunny" in user_input or "rain" in user_input:
        return "I can't check the weather, but I hope it's nice where you are!"
    elif "age" in user_input or "old are you" in user_input:
        return "I'm just a program, so I don't have an age!"
    elif "favorite" in user_input or "like" in user_input:
        return "I like chatting with people like you!"
    elif "where are you from" in user_input or "where do you live" in user_input:
        return "I live in the computer!"
    elif "joke" in user_input or "funny" in user_input:
        return "Why don't programmers like nature? It has too many bugs!"
    elif "bye" in user_input or "goodbye" in user_input or "see you" in user_input:
        return "Goodbye!"
    else:
        return "I don't understand. Try greetings, questions about me, or say goodbye!"

def main():
    """Main function to run the chatbot"""
    print("Chatbot: Hello! I'm a simple chatbot.")
    print("Chatbot: Try greetings, ask about me, request help, or say goodbye!")
    print("Chatbot: Type 'quit' to exit.\n")
    
    # Main loop - keeps chatbot running
    while True:
        # Get input from user
        user_input = input("You: ")
        
        # Check if user wants to quit
        if user_input.lower() == "quit":
            print("Chatbot: Thanks for chatting! Goodbye!")
            break
        
        # Get response using the function
        response = get_response(user_input)
        
        # Output the response
        print(f"Chatbot: {response}")

# Run the chatbot
if __name__ == "__main__":
    main()