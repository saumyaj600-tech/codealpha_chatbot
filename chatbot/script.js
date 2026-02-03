// Chatbot response function - same logic as Python version
function getBotResponse(userInput) {
    const input = userInput.toLowerCase();
    
    if (input.includes("hello") || input.includes("hi") || input.includes("hey")) {
        return "Hi!";
    } else if (input.includes("how are you") || input.includes("how do you do")) {
        return "I'm fine, thanks!";
    } else if (input.includes("what is your name") || input.includes("who are you")) {
        return "I'm a simple chatbot!";
    } else if (input.includes("what can you do") || input.includes("help")) {
        return "I can chat with you! Try greetings, ask how I am, or say goodbye.";
    } else if (input.includes("thank you") || input.includes("thanks")) {
        return "You're welcome!";
    } else if (input.includes("good morning")) {
        return "Good morning! How are you today?";
    } else if (input.includes("good night")) {
        return "Good night! Sleep well!";
    } else if (input.includes("weather") || input.includes("sunny") || input.includes("rain")) {
        return "I can't check the weather, but I hope it's nice where you are!";
    } else if (input.includes("age") || input.includes("old are you")) {
        return "I'm just a program, so I don't have an age!";
    } else if (input.includes("favorite") || input.includes("like")) {
        return "I like chatting with people like you!";
    } else if (input.includes("where are you from") || input.includes("where do you live")) {
        return "I live in the computer!";
    } else if (input.includes("joke") || input.includes("funny")) {
        return "Why don't programmers like nature? It has too many bugs!";
    } else if (input.includes("bye") || input.includes("goodbye") || input.includes("see you")) {
        return "Goodbye!";
    } else {
        return "I don't understand. Try greetings, questions about me, or say goodbye!";
    }
}

// Add message to chat
function addMessage(content, isUser = false) {
    const chatMessages = document.getElementById('chatMessages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${isUser ? 'user-message' : 'bot-message'}`;
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    messageContent.textContent = content;
    
    messageDiv.appendChild(messageContent);
    chatMessages.appendChild(messageDiv);
    
    // Scroll to bottom
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Handle sending message
function sendMessage() {
    const userInput = document.getElementById('userInput');
    const message = userInput.value.trim();
    
    if (message === '') return;
    
    // Add user message
    addMessage(message, true);
    
    // Clear input
    userInput.value = '';
    
    // Get bot response after a short delay
    setTimeout(() => {
        const response = getBotResponse(message);
        addMessage(response, false);
    }, 500);
}

// Event listeners
document.addEventListener('DOMContentLoaded', function() {
    const userInput = document.getElementById('userInput');
    const sendButton = document.getElementById('sendButton');
    
    // Send message on button click
    sendButton.addEventListener('click', sendMessage);
    
    // Send message on Enter key press
    userInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
    
    // Focus on input field
    userInput.focus();
});