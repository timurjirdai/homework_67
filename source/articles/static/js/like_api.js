document.addEventListener(
    "DOMContentLoaded",
    () => {
        let buttons = document.querySelectorAll(".like-btn");

        buttons.forEach(button => {

            button.addEventListener(
                "click",
                (event) => {

                    event.preventDefault();

                    fetch(button.dataset.url, {
                        method: "POST",
                        headers: {
                            "X-CSRFToken": getCookie("csrftoken")
                        }
                    })
                    .then(response => {
                        return response.json();
                    })
                    .then(data => {
                    
                        const counter = document.getElementById(button.dataset.counterId);
                        counter.textContent = data.likes_count;
                    
                        const heart = button.querySelector(".heart");
                    
                        if (data.liked) {
                            heart.textContent = "❤️";
                        } else {
                            heart.textContent = "🤍";
                        }
                    })
                    .catch(error => {
                        console.error(error);
                    });
                }
            );
        });
    }
);



function getCookie(name) {
    let cookieValue = null;
    let cookies = document.cookie.split(";");

    for (let cookie of cookies) {
        cookie = cookie.trim();

        if (cookie.startsWith(name + "=")) {
            cookieValue = cookie.substring(
                name.length + 1
            );
            break;
        }
    }
    return cookieValue;
}