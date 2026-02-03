# Simple Rule-Based Chatbot

A basic chatbot using fundamental Python concepts: if-elif statements, functions, loops, and input/output.

## Key Concepts Used

- **if-elif statements**: Pattern matching for user input
- **Functions**: `get_response()` and `main()` to organize code
- **Loops**: `while` loop to keep chatbot running
- **Input/Output**: `input()` to get user messages, `print()` for responses

## Supported Inputs & Responses

| User Input | Chatbot Response |
|------------|------------------|
| "hello", "hi", "hey" | "Hi!" |
| "how are you", "how do you do" | "I'm fine, thanks!" |
| "what is your name", "who are you" | "I'm a simple chatbot!" |
| "what can you do", "help" | "I can chat with you! Try greetings, ask how I am, or say goodbye." |
| "thank you", "thanks" | "You're welcome!" |
| "good morning" | "Good morning! How are you today?" |
| "good night" | "Good night! Sleep well!" |
| "weather", "sunny", "rain" | "I can't check the weather, but I hope it's nice where you are!" |
| "age", "old are you" | "I'm just a program, so I don't have an age!" |
| "favorite", "like" | "I like chatting with people like you!" |
| "where are you from", "where do you live" | "I live in the computer!" |
| "joke", "funny" | "Why don't programmers like nature? It has too many bugs!" |
| "bye", "goodbye", "see you" | "Goodbye!" |
| Other inputs | "I don't understand..." |

## Usage

Run the chatbot:
```bash
python chatbot.py
```

Example conversation:
```
Chatbot: Hello! I'm a simple chatbot.
You: hello
Chatbot: Hi!
You: how are you
Chatbot: I'm fine, thanks!
You: bye
Chatbot: Goodbye!
You: quit
Chatbot: Thanks for chatting! Goodbye!
```

## Code Structure

1. **get_response() function**: Uses if-elif to match input and return appropriate response
2. **main() function**: Contains the main loop and handles user interaction
3. **while loop**: Keeps the chatbot running until user types "quit"
4. **input/output**: Gets user input and displays chatbot responses