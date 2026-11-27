const chatForm =
document.getElementById("chatForm");

const messageInput =
document.getElementById("messageInput");

const chatMessages =
document.getElementById("chatMessages");

const loader =
document.getElementById("loader");

let history = [];

/* Quick Action Buttons */

function fillPrompt(text){

    messageInput.value = text;

    messageInput.focus();

}

/* Typewriter Animation */

function typeMessage(role,text){

    const div =
    document.createElement("div");

    div.className =
    `message ${role}`;

    chatMessages.appendChild(div);

    let i = 0;

    const typing =
    setInterval(() => {

        div.innerHTML =
        text.substring(0,i);

        i++;

        chatMessages.scrollTop =
        chatMessages.scrollHeight;

        if(i > text.length){

            clearInterval(
                typing
            );

        }

    },15);

}

/* User Message */

function addUserMessage(text){

    const div =
    document.createElement("div");

    div.className =
    "message user";

    div.innerHTML =
    text;

    chatMessages.appendChild(div);

    chatMessages.scrollTop =
    chatMessages.scrollHeight;

}

/* Loader */

function showLoader(){

    loader.classList.remove(
        "hidden"
    );

}

function hideLoader(){

    loader.classList.add(
        "hidden"
    );

}

/* Confetti */

function launchConfetti(){

    for(let i=0;i<40;i++){

        const item =
        document.createElement(
            "div"
        );

        item.innerHTML =
        ["🎉","✨","🚀","🤖"][
            Math.floor(
                Math.random()*4
            )
        ];

        item.style.position =
        "fixed";

        item.style.left =
        Math.random()*100 +
        "vw";

        item.style.top =
        "-50px";

        item.style.fontSize =
        "30px";

        item.style.zIndex =
        "9999";

        document.body
        .appendChild(
            item
        );

        let pos = -50;

        const fall =
        setInterval(()=>{

            pos += 8;

            item.style.top =
            pos+"px";

            if(
                pos >
                window.innerHeight
            ){

                clearInterval(
                    fall
                );

                item.remove();
            }

        },20);

    }

}

/* Startup Message */

window.onload = () => {

    typeMessage(
        "assistant",
        "🚀 Mourio AI Core Online.\n\nWelcome to the Cyber Operations Center.\n\nAsk me about assets, tickets, policies, support teams or incident drafts."
    );

};

/* Form Submit */

chatForm.addEventListener(
"submit",
async function(event){

    event.preventDefault();

    const message =
    messageInput.value.trim();

    if(!message){

        return;
    }

    addUserMessage(
        message
    );

    history.push({
        role:"user",
        content:message
    });

    messageInput.value="";

    showLoader();

    try{

        const response =
        await fetch(
            "/api/chat",
            {
                method:"POST",

                headers:{
                    "Content-Type":
                    "application/json"
                },

                body:JSON.stringify({

                    message:
                    message,

                    history:
                    history

                })
            }
        );

        const data =
        await response.json();

        hideLoader();

        const answer =
        data.answer ||
        "⚠ No response received.";

        history.push({

            role:
            "assistant",

            content:
            answer

        });

        typeMessage(
            "assistant",
            answer
        );

        if(
            answer.includes(
                "Awaiting Human Review"
            )
        ){

            launchConfetti();

        }

    }

    catch(error){

        hideLoader();

        typeMessage(
            "assistant",
            "⚠ Connection to Mourio AI Core lost.\n\nPlease check if FastAPI and Ollama are running."
        );

        console.error(
            error
        );

    }

});