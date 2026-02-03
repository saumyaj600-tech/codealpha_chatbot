# Test the chatbot functions without interactive input
from chatbot import get_response

# Test different inputs
test_inputs = [
    "hello",
    "how are you", 
    "what is your name",
    "help",
    "thank you",
    "good morning",
    "weather",
    "joke",
    "bye",
    "random text"
]

print("Testing chatbot responses:")
print("=" * 40)

for test_input in test_inputs:
    response = get_response(test_input)
    print(f"Input: '{test_input}' -> Response: '{response}'")