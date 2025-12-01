document.getElementById('chat-form').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent the default form submission (page reload)
const messageInput = document.getElementById('chat-input');
    const message = messageInput.value;

    if (message.trim() !== '') {
        const chatDisplay = document.getElementById('chat-box');
        const newMessageElement = document.createElement('p');
        newMessageElement.textContent = "You: " + message; // Display the input
        chatDisplay.appendChild(newMessageElement);
    const form = event.target;
    const formData = new FormData(form);
    // Clear the input field
    messageInput.value = '';
    fetch('/send_message', { // The URL of your Flask endpoint
        method: 'POST',
        body: formData,
    })
    .then(response => response.json()) // Assuming Flask returns JSON
    .then(data => {
        // Handle the response (e.g., append the new message to the chat box)
        const chatBox = document.getElementById('chat-box');
        const newMessageOutput = document.createElement('p');
        newMessageOutput.textContent = data.user + ': ' + data.agent_reply;
        chatBox.appendChild(newMessageOutput);
        form.reset(); // Clear the input field
    })
    .catch(error => {
        console.error('Error:', error);
    });
    }
});


