const API = "http://127.0.0.1:8000";

async function createTicket() {
    const issue = document.getElementById("issue").value;

    if (!issue) {
        alert("Please enter an issue");
        return;
    }

    await fetch(`${API}/ticket`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            issue: issue
        })
    });

    document.getElementById("issue").value = "";

    loadTickets();
}
async function loadTickets() {

    const response = await fetch(`${API}/tickets`);

    const tickets = await response.json();

    let html = "";

    tickets.forEach(ticket => {

        html += `
        <div class="ticket">
            <h3>Ticket #${ticket.id}</h3>

            <p><strong>Issue:</strong> ${ticket.issue}</p>

            <p><strong>AI Suggestion:</strong>
            ${ticket.solution}</p>

            <p><strong>Severity:</strong>
            ${ticket.severity}</p>

            <p><strong>Status:</strong>
            ${ticket.status}</p>

            <small>${ticket.time}</small>
        </div>
        `;
    });

    document.getElementById("ticketList").innerHTML = html;
}
loadTickets();