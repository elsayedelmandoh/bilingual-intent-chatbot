const composer = document.querySelector('#composer');
const input = document.querySelector('#message');
const send = document.querySelector('#send');
const status = document.querySelector('#status');
const messages = document.querySelector('#messages');
const badges = {
  keras_model: 'English · Keras model',
  arabic_patterns: 'Arabic · pattern match',
  fallback: 'No matching intent',
};

function appendMessage(kind, text, result) {
  const entry = document.createElement('li');
  entry.className = `entry ${kind}`;
  const meta = document.createElement('span');
  meta.className = 'meta';
  meta.textContent = result ? `Chatbot  /  ${badges[result.method]}` : 'You';
  const content = document.createElement('p');
  content.dir = 'auto';
  if (result) content.lang = result.language;
  content.textContent = text;
  entry.append(meta, content);
  messages.append(entry);
  messages.scrollTop = messages.scrollHeight;
}

composer.addEventListener('submit', async (event) => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message || send.disabled) return;
  send.disabled = true;
  input.value = '';
  status.textContent = '';
  appendMessage('own', message);
  try {
    const response = await fetch('/api/chat', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({message}),
    });
    if (!response.ok) throw new Error('Chat request did not succeed');
    const result = await response.json();
    appendMessage('bot', result.text, result);
  } catch {
    status.textContent = 'Could not get a reply. Check that the local server is running and try again.';
    if (!input.value) input.value = message;
  } finally {
    send.disabled = false;
    input.focus();
  }
});

for (const example of document.querySelectorAll('.example')) {
  example.addEventListener('click', () => {
    input.value = example.textContent.trim();
    input.focus();
  });
}
