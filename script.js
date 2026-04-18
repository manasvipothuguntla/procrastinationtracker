function searchTasks() {
    let input = document.getElementById("search").value.toLowerCase();
    let cards = document.querySelectorAll(".card");

    cards.forEach(card => {
        let title = card.getAttribute("data-title").toLowerCase();

        if (title.includes(input)) {
            card.style.display = "block";
        } else {
            card.style.display = "none";
        }
    });
}

function filterTasks(type) {
    let cards = document.querySelectorAll(".card");

    cards.forEach(card => {
        if (type === "all") {
            card.style.display = "block";
        } else if (type === "done" && card.classList.contains("done")) {
            card.style.display = "block";
        } else if (type === "pending" && !card.classList.contains("done")) {
            card.style.display = "block";
        } else {
            card.style.display = "none";
        }
    });
}