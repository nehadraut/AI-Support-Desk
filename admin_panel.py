import pandas as pd
import plotly.express as px
import streamlit as st
import database as db
import rag

def show():
    page = st.sidebar.radio("Menu", ["Dashboard", "Tickets", "Customers", "Conversations", "Documents", "Feedback"])
    st.header(page)
    customers = db.query("SELECT customer_id,name,email,phone,created_at FROM customers")
    tickets = db.query("SELECT * FROM tickets ORDER BY created_at DESC")
    chats = db.query("SELECT * FROM conversations ORDER BY conversation_id DESC")
    if page == "Dashboard":
        cols = st.columns(5)
        cols[0].metric("Customers", len(customers))
        cols[1].metric("Tickets", len(tickets))
        for col, s in zip(cols[2:], ["Open", "Resolved", "Escalated"]):
            col.metric(s, sum(t["status"] == s for t in tickets))
        for rows, field in [(tickets, "status"), (tickets, "priority"), (chats, "sentiment")]:
            if rows:
                st.plotly_chart(px.histogram(pd.DataFrame(rows), x=field, title=field.title()))
    elif page == "Tickets":
        st.dataframe(tickets)
        if tickets:
            by_id = {t["ticket_id"]: t for t in tickets}
            tid = st.selectbox("Ticket", list(by_id))
            status = st.selectbox("Status", db.STATUSES, db.STATUSES.index(by_id[tid]["status"]), key=f"s{tid}")
            priority = st.selectbox("Priority", db.PRIORITIES, db.PRIORITIES.index(by_id[tid]["priority"]), key=f"p{tid}")
            if st.button("Save changes"):
                db.query("UPDATE tickets SET status=?,priority=?,updated_at=CURRENT_TIMESTAMP WHERE ticket_id=?", (status, priority, tid))
                st.rerun()
    elif page == "Customers":
        st.dataframe(customers)
        if customers:
            by_id = {c["customer_id"]: c for c in customers}
            cid = st.selectbox("Customer ID", list(by_id))
            name = st.text_input("Name", by_id[cid]["name"], key=f"n{cid}")
            phone = st.text_input("Phone", by_id[cid]["phone"], key=f"f{cid}")
            if st.button("Save customer"):
                db.query("UPDATE customers SET name=?,phone=? WHERE customer_id=?", (name, phone, cid))
                st.rerun()
    elif page == "Conversations":
        st.dataframe(chats)
    elif page == "Documents":
        file = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])
        if file and st.button("Add to knowledge base"):
            try:
                st.success(f"Added {rag.add_document(file)} chunks.")
            except Exception as e:
                st.error(f"Upload failed: {e}")
        for name in rag.list_documents():
            if st.button(f"Delete {name}"):
                rag.delete_document(name)
                st.rerun()
    else:
        st.dataframe(db.query("SELECT * FROM feedback"))