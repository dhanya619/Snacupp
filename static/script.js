// THEME TOGGLE

const themeBtn = document.querySelector(".theme-btn");

if(themeBtn){

    // Load saved theme

    const savedTheme = localStorage.getItem("theme");

    if(savedTheme === "dark"){

        document.body.classList.add("dark-mode");
        themeBtn.innerHTML = "🌙";

    }

    else{

        themeBtn.innerHTML = "🌞";

    }

    // Toggle theme

    themeBtn.addEventListener("click", () => {

        document.body.classList.toggle("dark-mode");

        if(document.body.classList.contains("dark-mode")){

            themeBtn.innerHTML = "🌙";

            localStorage.setItem("theme", "dark");

        }

        else{

            themeBtn.innerHTML = "🌞";

            localStorage.setItem("theme", "light");

        }

    });

}

// SHOW / HIDE PASSWORD

function togglePassword(){

    const passwordInput = document.getElementById("password");

    if(!passwordInput){
        return;
    }

    if(passwordInput.type === "password"){

        passwordInput.type = "text";

    }

    else{

        passwordInput.type = "password";

    }

}

// WELCOME QUOTES


const quotes = [

    "✨ Every healthy choice is a gift to your future self.",

    "🌱 Small nutritious habits create big results.",

    "🍎 Eat smart, stay strong, live better.",

    "💪 Healthy snacks fuel healthy dreams.",

    "🌟 Your wellness journey starts with one good choice.",

    "🥗 Good food, good mood, good life.",

    "🚀 Energy grows where nutrition flows."

];

const quoteElement = document.getElementById("welcomeQuote");

if(quoteElement){

    const randomQuote =
        quotes[Math.floor(Math.random() * quotes.length)];

    quoteElement.innerHTML = randomQuote;

}