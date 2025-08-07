const inputField = document.getElementById('inputField');
const dynamicHeader = document.getElementById('dynamicHeader');

inputField.addEventListener('input', () => {
    dynamicHeader.textContent = inputField.value || "Your text will appear here";
});