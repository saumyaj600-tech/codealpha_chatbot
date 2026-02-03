def test_response(user_input):
    user_input = user_input.lower()
    
    if "hello" in user_input:
        return "Hi!"
    elif "how are you" in user_input:
        return "I'm fine, thanks!"
    elif "joke" in user_input:
        return "Why don't programmers like nature? It has too many bugs!"
    else:
        return "I don't understand."

# Test the function
print("Test 1:", test_response("hello"))
print("Test 2:", test_response("how are you"))
print("Test 3:", test_response("joke"))
print("Test 4:", test_response("random"))