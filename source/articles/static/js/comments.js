document.addEventListener(
    "DOMContentLoaded",
    () => {

    let counters = document.querySelectorAll(
        ".comments-count"
    );

    counters.forEach(counter => {
        fetch(counter.dataset.url)

        .then(response =>
            response.json()
        )

        .then(data => {

            counter.textContent =
                data.comments_count;

        })
    })
})