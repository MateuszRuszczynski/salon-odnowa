/* =============================================
   ODNOWA – chat.js
   Widget chatbota — UI i komunikacja z backendem
   ============================================= */

const chatToggle   = document.getElementById('chat-toggle');
const chatPanel    = document.getElementById('chat-panel');
const chatMessages = document.getElementById('chat-messages');
const chatForm     = document.getElementById('chat-form');
const chatInput    = document.getElementById('chat-input');

const iconOpen  = chatToggle?.querySelector('.chat-widget__icon--open');
const iconClose = chatToggle?.querySelector('.chat-widget__icon--close');

/* ── Otwieranie / zamykanie panelu ── */
if (chatToggle && chatPanel) {
  chatToggle.addEventListener('click', () => {
    const isOpen = chatPanel.hasAttribute('hidden');

    if (isOpen) {
      chatPanel.removeAttribute('hidden');
      chatToggle.setAttribute('aria-expanded', 'true');
      iconOpen.setAttribute('hidden', '');
      iconClose.removeAttribute('hidden');
      chatInput?.focus();
    } else {
      chatPanel.setAttribute('hidden', '');
      chatToggle.setAttribute('aria-expanded', 'false');
      iconOpen.removeAttribute('hidden');
      iconClose.setAttribute('hidden', '');
    }
  });
}

/* ── Helpers ── */
function appendMessage(text, role) {
  const div = document.createElement('div');
  div.classList.add('chat-message', `chat-message--${role}`);
  const p = document.createElement('p');
  p.textContent = text;
  div.appendChild(p);
  chatMessages.appendChild(div);
  chatMessages.scrollTop = chatMessages.scrollHeight;
  return div;
}

function showTyping() {
  const div = document.createElement('div');
  div.classList.add('chat-message', 'chat-message--typing');
  div.id = 'chat-typing';
  const p = document.createElement('p');
  p.textContent = 'Asystentka pisze…';
  div.appendChild(p);
  chatMessages.appendChild(div);
  chatMessages.scrollTop = chatMessages.scrollHeight;
}

function removeTyping() {
  document.getElementById('chat-typing')?.remove();
}

/* ── Wysyłanie wiadomości ── */
if (chatForm) {
  chatForm.addEventListener('submit', async (e) => {
    e.preventDefault();

    const text = chatInput.value.trim();
    if (!text) return;

    chatInput.value = '';
    chatInput.disabled = true;

    appendMessage(text, 'user');
    showTyping();

    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: text }),
      });

      removeTyping();

      if (response.ok) {
        const data = await response.json();
        appendMessage(data.reply, 'bot');
      } else {
        appendMessage('Przepraszam, coś poszło nie tak. Spróbuj ponownie za chwilę.', 'bot');
      }
    } catch {
      removeTyping();
      appendMessage('Brak połączenia. Sprawdź internet i spróbuj ponownie.', 'bot');
    } finally {
      chatInput.disabled = false;
      chatInput.focus();
    }
  });
}
