const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const chatMessages = document.getElementById("chatMessages");
const welcome = document.getElementById("welcome");
const sendButton = document.getElementById("sendButton");

function addMessage(role, text) {
    const message = document.createElement("div");
    message.className = `message ${role}`;

    const label = document.createElement("div");
    label.className = "role";
    label.textContent = role === "user"
        ? "You"
        : "Constitution AI";

    const content = document.createElement("div");
    content.className = "content";

    // Use textContent to prevent injected HTML from executing.
    content.textContent = text;

    message.appendChild(label);
    message.appendChild(content);

    chatMessages.appendChild(message);
    chatMessages.scrollTop = chatMessages.scrollHeight;

    return message;
}

async function sendMessage(question) {
    const text = question.trim();

    if (!text || sendButton.disabled) {
        return;
    }

    welcome.style.display = "none";
    chatMessages.classList.add("active");

    addMessage("user", text);

    messageInput.value = "";
    messageInput.style.height = "auto";

    sendButton.disabled = true;

    const loading = addMessage("assistant", "Searching the Constitution...");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: text
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.error || "Something went wrong."
            );
        }

        loading.querySelector(".content").textContent = data.answer;

    } catch (error) {
        loading.querySelector(".content").textContent =
            "Sorry, I couldn't generate an answer. " + error.message;

    } finally {
        sendButton.disabled = false;
        messageInput.focus();
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }
}

chatForm.addEventListener("submit", function (event) {
    event.preventDefault();
    sendMessage(messageInput.value);
});

messageInput.addEventListener("input", function () {
    this.style.height = "auto";
    this.style.height = Math.min(this.scrollHeight, 140) + "px";
});

messageInput.addEventListener("keydown", function (event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        chatForm.requestSubmit();
    }
});

function askSuggestion(button) {
    const question = button.innerText
        .replace("↗", "")
        .trim();

    const questions = {
        "Fundamental Rights":
            "What are the fundamental rights in the Indian Constitution?",
        "Article 21":
            "Explain Article 21 of the Indian Constitution.",
        "Right to Equality":
            "What does Article 14 say about the right to equality?",
        "Fundamental Duties":
            "What are the fundamental duties of Indian citizens?"
    };

    const title = question.split("\n")[0].trim();

    sendMessage(
        questions[title] || question
    );
}

function newChat() {
    chatMessages.replaceChildren();
    chatMessages.classList.remove("active");
    welcome.style.display = "";
    messageInput.value = "";
    messageInput.focus();
}