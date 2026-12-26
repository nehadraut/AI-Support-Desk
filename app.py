import streamlit as st
import auth, admin_panel, customer_panel
from database import init_db
from ui import style, banner

st.set_page_config(page_title="Support Desk", page_icon=":material/support_agent:", layout="wide")
style()
init_db()
auth.seed_admin()

if "user" not in st.session_state:
    _, middle, _ = st.columns([1, 2, 1])
    with middle:
        banner("Support Desk", "Get answers, report problems and track your tickets.")
        login, signup, staff = st.tabs(["Sign in", "Create account", "Administrator"])
        for tab, admin in [(login, False), (staff, True)]:
            with tab, st.form("admin_form" if admin else "customer_form"):
                ident = st.text_input("Username" if admin else "Email")
                pw = st.text_input("Password", type="password")
                if st.form_submit_button("Sign in", type="primary", use_container_width=True):
                    user = auth.login("admins" if admin else "customers", "username" if admin else "email", ident, pw)
                    if user:
                        st.session_state.update(user=user, admin=admin)
                        st.rerun()
                    st.error("Incorrect login details.")
        with signup, st.form("register_form"):
            name = st.text_input("Full name")
            email = st.text_input("Email")
            phone = st.text_input("Phone")
            pw = st.text_input("Password (8+ characters)", type="password")
            if st.form_submit_button("Create account", type="primary", use_container_width=True):
                error = auth.register(name, email, pw, phone)
                if error:
                    st.error(error)
                else:
                    st.success("Account created. You can now sign in.")
else:
    st.sidebar.title("Support Desk")
    if st.session_state.admin:
        st.sidebar.write("Administrator")
        admin_panel.show()
    else:
        st.sidebar.write(st.session_state.user["name"])
        customer_panel.show(st.session_state.user)
    st.sidebar.divider()
    if st.sidebar.button("Sign out", use_container_width=True):
        st.session_state.clear()
        st.rerun()