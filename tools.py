import database as db
import rag

def tool(name, desc, **props):
    return {"type": "function", "name": name, "description": desc, "strict": False,
            "parameters": {"type": "object", "properties": props, "required": list(props)}}

S = {"type": "string"}
TOOLS = [
    tool("create_support_ticket", "Register a complaint once the problem is clear.",
         complaint=S, priority={"type": "string", "enum": db.PRIORITIES}),
    tool("check_ticket_status", "Look up a ticket by ID.", ticket_id=S),
    tool("search_knowledge_base", "Search company policy documents.", question=S),
    tool("escalate_complaint", "Send a serious or unresolved complaint to a human. Use an empty ticket_id if none exists.",
         ticket_id=S, complaint=S),
]

def run_tool(name, args, cid):
    # cid comes from the login session, never from the model
    if name == "create_support_ticket":
        return {"ticket_id": db.create_ticket(cid, args["complaint"], args["priority"])}
    if name == "check_ticket_status":
        return db.get_ticket(args["ticket_id"], cid) or {"error": "Ticket not found"}
    if name == "search_knowledge_base":
        return {"context": rag.search(args["question"])}
    if name == "escalate_complaint":
        tid = args.get("ticket_id", "").strip().upper()
        if tid and not db.get_ticket(tid, cid):
            return {"error": "Ticket not found"}
        tid = tid or db.create_ticket(cid, args["complaint"], "High")
        db.query("UPDATE tickets SET priority='High', status='Escalated', escalation_status='Needs human', updated_at=CURRENT_TIMESTAMP WHERE ticket_id=?", (tid,))
        return {"ticket_id": tid, "status": "Escalated"}
    return {"error": "Unknown tool"}