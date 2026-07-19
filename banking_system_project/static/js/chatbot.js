// Chatbot Elements
const icon = document.getElementById("chatbot-icon");
const box = document.getElementById("chatbot-box");
const body = document.getElementById("chat-body");
const input = document.getElementById("message");
const sendBtn = document.getElementById("send-btn");

// Open / Close Chatbot
icon.addEventListener("click", function () {

    if (box.style.display === "block") {
        box.style.display = "none";
    } else {
        box.style.display = "block";
        input.focus();
    }

});

// Get CSRF Token
function getCookie(name) {

    let cookieValue = null;

    if (document.cookie && document.cookie !== "") {

        const cookies = document.cookie.split(";");

        for (let i = 0; i < cookies.length; i++) {

            const cookie = cookies[i].trim();

            if (cookie.startsWith(name + "=")) {

                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;

            }

        }

    }

    return cookieValue;

}

// Add Message to Chat Window
function addMessage(message, sender) {

    let align = sender === "user" ? "right" : "left";
    let color = sender === "user" ? "#0d6efd" : "#eeeeee";
    let textColor = sender === "user" ? "white" : "black";

    body.innerHTML += `
        <div style="text-align:${align};margin:10px;">
            <span style="
                display:inline-block;
                padding:10px 15px;
                border-radius:15px;
                background:${color};
                color:${textColor};
                max-width:80%;
                word-wrap:break-word;
            ">
                ${message}
            </span>
        </div>
    `;

    body.scrollTop = body.scrollHeight;

}

// Send Message
function sendMessage() {

    const message = input.value.trim();

    if (message === "") {
        return;
    }

    addMessage(message, "user");

    input.value = "";

    fetch("/chatbot/", {

        method: "POST",

        headers: {

            "Content-Type": "application/json",
            "X-CSRFToken": document.querySelector("[name=csrfmiddlewaretoken]").value
        },

        
        body: JSON.stringify({

            message: message

        })

    })

    .then(response => {

        if (!response.ok) {
            throw new Error("Server Error");
        }

        return response.json();

    })

    .then(data => {

        addMessage(data.reply, "bot");

    })

    .catch(error => {

        console.error(error);

        addMessage("Sorry! Something went wrong.", "bot");

    });

}

// Send Button
sendBtn.addEventListener("click", sendMessage);

// Press Enter
input.addEventListener("keypress", function (event) {

    if (event.key === "Enter") {

        event.preventDefault();

        sendMessage();

    }

});