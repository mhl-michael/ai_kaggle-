// script.js
document.getElementById('chat-form').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent default form submission (page reload)

    const messageInput = document.getElementById('message-input');
    const message = messageInput.value;

    if (message.trim() !== '') {
        const chatDisplay = document.getElementById('chat-display');
        const newMessageElement = document.createElement('p');
        newMessageElement.textContent = "You: " + message; // Display the input
        chatDisplay.appendChild(newMessageElement);

        // Clear the input field
        messageInput.value = '';

        // Optional: Simulate server-side processing and display a response
        setTimeout(() => {
            const botResponseElement = document.createElement('p');
            botResponseElement.textContent = "Bot: Received your message: '" + message + "'";
            chatDisplay.appendChild(botResponseElement);
            chatDisplay.scrollTop = chatDisplay.scrollHeight; // Scroll to bottom
        }, 500);
    }
});
