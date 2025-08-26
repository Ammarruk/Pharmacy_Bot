// -------------------------------
// 1. Send message to backend
// -------------------------------
async function sendMessage() {
  const input = document.getElementById("message");
  const chatBox = document.getElementById("chat-box");
  const message = input.value.trim();
  if (!message) return;

  appendMessage(message, "user-message");
  input.value = "";
  chatBox.scrollTop = chatBox.scrollHeight;

  // Typing indicator
  const typingIndicator = document.createElement("div");
  typingIndicator.className = "typing";
  typingIndicator.innerText = "Bot is typing...";
  chatBox.appendChild(typingIndicator);
  chatBox.scrollTop = chatBox.scrollHeight;

  try {
    // ✅ Send JSON instead of form-data
    const res = await fetch("/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }) 
    });

    const data = await res.json();
    chatBox.removeChild(typingIndicator);
    appendMessage(data.response, "bot-message");
  } catch (error) {
    chatBox.removeChild(typingIndicator);
    appendMessage("⚠️ Error: Could not connect to server.", "bot-message");
  }
}

// -------------------------------
// 2. Append messages to chat window
// -------------------------------
function appendMessage(text, className) {
  const chatBox = document.getElementById("chat-box");
  const bubble = document.createElement("div");
  bubble.className = "message " + className;
  bubble.innerText = text;
  chatBox.appendChild(bubble);
  chatBox.scrollTop = chatBox.scrollHeight;
}

// -------------------------------
// 3. Handle "Enter" key press
// -------------------------------
document.addEventListener("DOMContentLoaded", () => {
  const input = document.getElementById("message");
  input.addEventListener("keydown", function (e) {
    if (e.key === "Enter") {
      sendMessage();
    }
  });
});
