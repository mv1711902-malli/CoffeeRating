
const coffeeList = document.getElementById("coffee-list");

// Load coffee items from database
async function loadCoffees() {

    try {
        const response = await fetch("/coffees");
        const coffees = await response.json();

        coffeeList.innerHTML = "";

        coffees.forEach(coffee => {

            const card = document.createElement("div");
            card.className = "coffee-card";

            const heading = document.createElement("h3");
            heading.textContent = "☕ " + coffee.name;

            const count = document.createElement("p");
            count.className = "vote-count";
            count.textContent = "Votes: " + coffee.votes;

            const button = document.createElement("button");
            button.textContent = "Vote Now";

            button.addEventListener("click", () => {
                submitVote(coffee.id, button, count);
            });

            card.appendChild(heading);
            card.appendChild(count);
            card.appendChild(button);

            coffeeList.appendChild(card);
        });

    } catch (error) {
        coffeeList.textContent = "Unable to load coffee items.";
    }
}


// Submit vote to Python backend
async function submitVote(id, button, count) {

    button.disabled = true;

    try {
        const response = await fetch(`/vote/${id}`, {
            method: "POST"
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error);
        }

        count.textContent =
            "Votes: " + result.coffee.votes;

        button.textContent = "Voted!";

        setTimeout(() => {
            button.textContent = "Vote Now";
        }, 1000);

    } catch (error) {
        alert("Voting failed. Please try again.");
    }

    button.disabled = false;
}


// Load items when page opens
loadCoffees();
