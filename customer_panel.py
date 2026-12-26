import hashlib
import streamlit as st
import database as db
from agent import ask
from ui import banner, say
from voice import speech_to_text, text_to_speech

def show(user):
    cid = user["customer_id"]
    page = st.sidebar.radio("Menu", ["Chat", "Voice", "Complaint", "Ticket status", "History", "Feedback"])
    banner(page, "We're here to help.")
    history = db.query("SELECT * FROM conversations WHERE customer_id=? ORDER BY conversation_id", (cid,))
    if page == "Chat":
        say("assistant", f"Hello {user['name']}, I'm your support assistant. How can I help you today?")
        for h in history[-10:]:
            say("user", h["user_message"])
            say("assistant", h["ai_response"])
        picked = None
        ideas = ["What is your refund policy?", "I want to report a problem", "Check my ticket status"]
        for col, idea in zip(st.columns(3), ideas):
            if col.button(idea, use_container_width=True):
                picked = idea
        if msg := st.chat_input("Type your message") or picked:
            say("user", msg)
            with st.spinner("Assistant is typing..."):
                reply = ask(cid, msg)
            say("assistant", reply)
    elif page == "Voice":
        audio = st.audio_input("Record your question")
        if audio:
            key = hashlib.md5(audio.getvalue()).hexdigest()
            if st.session_state.get("audio_key") != key:
                try:
                    text = speech_to_text(audio)
                    reply = ask(cid, text)
                    st.session_state.update(audio_key=key, voice=(text, reply))
                except Exception as e:
                    st.error(f"Voice error: {e}")
                    return
            text, reply = st.session_state.voice
            say("user", text)
            say("assistant", reply)
            try:
                st.audio(text_to_speech(reply), format="audio/mp3", autoplay=True)
            except Exception:
                st.warning("Audio playback is unavailable.")
    elif page == "Complaint":
        with st.form("complaint", clear_on_submit=True):
            text = st.text_area("Describe the problem")
            if st.form_submit_button("Create ticket") and text.strip():
                st.success(f"Ticket created: {db.create_ticket(cid, text.strip())}")
    elif page == "Ticket status":
        tid = st.text_input("Ticket ID")
        if tid:
            ticket = db.get_ticket(tid, cid)
            if ticket:
                st.table(ticket)
            else:
                st.error("Ticket not found.")
        st.dataframe(db.query("SELECT ticket_id,complaint,status,created_at FROM tickets WHERE customer_id=?", (cid,)))
    elif page == "History":
        st.dataframe(history)
    else:
        with st.form("feedback", clear_on_submit=True):
            rating = st.slider("Rating", 1, 5, 4)
            comments = st.text_area("Comments")
            if st.form_submit_button("Send feedback"):
                db.query("INSERT INTO feedback(customer_id,rating,comments) VALUES(?,?,?)", (cid, rating, comments))
                st.success("Feedback sent.")