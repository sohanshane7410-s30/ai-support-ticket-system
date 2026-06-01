from fastapi import FastAPI
from pydantic import BaseModel
import sqlite3
from datetime import datetime
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB setup
conn = sqlite3.connect("tickets.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tickets (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    issue TEXT,
    solution TEXT,
    severity TEXT,
    status TEXT,
    time TEXT
)
""")
conn.commit()

# request model
class Ticket(BaseModel):
    issue: str


# AI logic (same idea as frontend but backend version)
def analyze(issue: str):
    issue = issue.lower()

    if "login" in issue or "password" in issue:
        return "Authentication Issue → reset password / check SSO", "HIGH"

    elif "slow" in issue or "lag" in issue:
        return "Performance Issue → check CPU/RAM/cache", "MEDIUM"

    elif "database" in issue or "sql" in issue:
        return "Database Issue → check DB connection/logs", "CRITICAL"

    elif "network" in issue or "vpn" in issue:
        return "Network Issue → check DNS/VPN/firewall", "HIGH"

    else:
        return "General Issue → escalate to L2 support", "LOW"


@app.post("/ticket")
def create_ticket(ticket: Ticket):
    solution, severity = analyze(ticket.issue)

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute("""
        INSERT INTO tickets (issue, solution, severity, status, time)
        VALUES (?, ?, ?, ?, ?)
    """, (ticket.issue, solution, severity, "OPEN", time))

    conn.commit()

    return {
        "message": "Ticket created",
        "issue": ticket.issue,
        "solution": solution,
        "severity": severity,
        "status": "OPEN"
    }


@app.get("/tickets")
def get_tickets():
    cursor.execute("SELECT * FROM tickets ORDER BY id DESC")
    rows = cursor.fetchall()

    return [
        {
            "id": r[0],
            "issue": r[1],
            "solution": r[2],
            "severity": r[3],
            "status": r[4],
            "time": r[5],
        }
        for r in rows
    ]