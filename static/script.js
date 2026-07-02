let sessionId = null;

async function sendMessage() {

    const input = document.getElementById("message");

    const message = input.value.trim();

    if (!message)
        return;

    addMessage("You", message, "user");

    input.value = "";

    const response = await fetch(
        "http://localhost:8000/api/chat",
        {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                message: message,

                session_id: sessionId

            })

        }
    );

    const data = await response.json();

    sessionId = data.session_id;

    addMessage(

        "Assistant",

        data.reply,

        "bot"

    );

}

function addMessage(sender, text, cssClass) {

    const box = document.getElementById("chat-box");

    box.innerHTML +=

        `<div class="${cssClass}">

            <b>${sender}:</b>

            ${text}

        </div>`;

    box.scrollTop = box.scrollHeight;

}