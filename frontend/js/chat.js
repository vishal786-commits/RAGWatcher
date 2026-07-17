// Chat page behaviour.
function addMessage(role, text) {
  const messages = document.getElementById("messages");
  const el = document.createElement("div");
  el.className = `msg ${role}`;
  el.textContent = text;
  messages.appendChild(el);
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage() {
  const input = document.getElementById("chat-input");
  const question = input.value.trim();
  if (!question) return;
  addMessage("user", question);
  input.value = "";

  try {
    const res = await window.api.chat(question);
    addMessage("bot", res.answer);
  } catch (err) {
    if (err.status === 501) {
      addMessage(
        "bot",
        "The generation pipeline is scaffolded but not implemented yet. Wire up retrieval + generation to get live answers."
      );
    } else {
      addMessage("bot", `Error: ${err.message}`);
    }
  }
}

function initChat() {
  document.getElementById("send-btn").addEventListener("click", sendMessage);
  document.getElementById("chat-input").addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  });
}

window.initChat = initChat;
