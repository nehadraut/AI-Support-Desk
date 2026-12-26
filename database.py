import sqlite3, uuid

STATUSES = ["Open", "In Progress", "Resolved", "Closed", "Escalated"]
PRIORITIES = ["Low", "Medium", "High"]

def query(sql, args=()):
    con = sqlite3.connect("support.db")
    con.row_factory = sqlite3.Row
    try:
        with con:
            return [dict(r) for r in con.execute(sql, args).fetchall()]
    finally:
        con.close()

def init_db():
    for table in [
        "customers(customer_id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, password_hash TEXT, phone TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)",
        "tickets(ticket_id TEXT PRIMARY KEY, customer_id INTEGER, complaint TEXT, priority TEXT, status TEXT DEFAULT 'Open', created_at TEXT DEFAULT CURRENT_TIMESTAMP, updated_at TEXT DEFAULT CURRENT_TIMESTAMP, escalation_status TEXT DEFAULT 'No')",
        "conversations(conversation_id INTEGER PRIMARY KEY, customer_id INTEGER, user_message TEXT, ai_response TEXT, sentiment TEXT, timestamp TEXT DEFAULT CURRENT_TIMESTAMP)",
        "feedback(feedback_id INTEGER PRIMARY KEY, customer_id INTEGER, rating INTEGER, comments TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)",
        "admins(admin_id INTEGER PRIMARY KEY, username TEXT UNIQUE, password_hash TEXT)",
    ]:
        query(f"CREATE TABLE IF NOT EXISTS {table}")

def create_ticket(cid, complaint, priority="Medium"):
    tid = "TKT-" + uuid.uuid4().hex[:8].upper()
    query("INSERT INTO tickets(ticket_id,customer_id,complaint,priority) VALUES(?,?,?,?)",
          (tid, cid, complaint, priority))
    return tid

def get_ticket(tid, cid):
    rows = query("SELECT * FROM tickets WHERE ticket_id=? AND customer_id=?",
                 (tid.strip().upper(), cid))
    return rows[0] if rows else None