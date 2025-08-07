const socket = io();

const sendBtn = document.getElementById('send');
const input = document.getElementById('message');
const messages = document.getElementById('messages');

sendBtn.addEventListener('click', () => {
    const msg = input.value.trim();
    if (msg) {
        socket.send(msg);
        input.value = '';
    }
});

socket.on('message', (msg) => {
    const li = document.createElement('li');
    li.textContent = msg;
    messages.appendChild(li);
});