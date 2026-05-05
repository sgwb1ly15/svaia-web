const chatMessages = document.getElementById('chat-messages');
const chatForm = document.getElementById('chat-form');
const chatInput = document.getElementById('chat-input');
const CHAT_API_URL = "https://sgwb1ly153.pythonanywhere.com/api/chat";

async function loadMessages() {
    try {
        const response = await fetch(CHAT_API_URL, {
            headers: { 'Authorization': `Bearer ${JWT_TOKEN}` }
        });
        
        if (response.ok) {
            const data = await response.json();
            chatMessages.innerHTML = '';
            data.forEach(msg => {
                const messageHtml = `
                    <div class="message ${msg.username === 'You' ? 'user-message' : 'system-message'}">
                        <strong>${msg.username}:</strong> 
                        <div class="message-content">${msg.text}</div>
                    </div>`;
                chatMessages.innerHTML += messageHtml;
            });
            chatMessages.scrollTop = chatMessages.scrollHeight;
        } else if (response.status === 401) {
            chatMessages.innerHTML = '<div class="alert alert-danger">Error de Autorización: Token inválido o ausente.</div>';
        }
    } catch (error) {
        chatMessages.innerHTML = '<div class="alert alert-danger">Error CORS o servidor caído. Verifica que el chat corre en puerto 5002.</div>';
        console.error("CORS / Network Error:", error);
    }
}

if (chatForm) {
    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const text = chatInput.value.trim();
        if (!text) return;
        
        chatInput.value = '';
        chatInput.disabled = true;

        try {
            const response = await fetch(CHAT_API_URL, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'Authorization': `Bearer ${JWT_TOKEN}`
                },
                body: JSON.stringify({ text })
            });

            if (response.ok) {
                await loadMessages();
            } else {
                alert('No tienes permiso para mandar mensajes.');
            }
        } catch (error) {
            alert('Error de conexión CORS');
        } finally {
            chatInput.disabled = false;
            chatInput.focus();
        }
    });

    if (typeof JWT_TOKEN !== 'undefined') {
        loadMessages();
        setInterval(loadMessages, 3000);
    }
}
