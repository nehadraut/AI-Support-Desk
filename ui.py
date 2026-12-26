import streamlit as st

BOT = ":material/support_agent:"
USER = ":material/person:"

CSS = """<style>
.stApp {background: linear-gradient(160deg, #EEF2FF 0%, #F8FAFC 45%, #ECFEFF 100%); color: #1E1B4B;}
[data-testid="stHeader"] {background: transparent;}
.block-container {max-width: 1100px; padding-top: 3.5rem;}
[data-testid="stSidebar"] {background: linear-gradient(180deg, #1E1B4B, #312E81);}
[data-testid="stSidebar"] :is(h1, h2, h3, p, label) {color: #F5F3FF;}
[data-testid="stSidebar"] .stButton button {background: rgba(255,255,255,.1); border-color: rgba(255,255,255,.3);}
.banner {background: linear-gradient(120deg, #4338CA, #0E7490); padding: 1.8rem 2rem; border-radius: 20px;
         margin-bottom: 1.5rem; box-shadow: 0 12px 30px rgba(67,56,202,.25);}
.banner h1 {color: #fff; font-size: 2rem; padding: 0; margin: 0;}
.banner p {color: #E0F2FE; margin: .4rem 0 0;}
[data-testid="stForm"], [data-testid="stMetric"], [data-testid="stChatMessage"] {
    background: #fff; border: 1px solid #E0E7FF; border-radius: 16px; box-shadow: 0 4px 14px rgba(30,27,75,.06);}
[data-testid="stMetric"] {padding: 1rem;}
.stButton button, .stFormSubmitButton button {border-radius: 999px; font-weight: 600;}
.stFormSubmitButton button {background: #4338CA; border-color: #4338CA; color: #fff;}
.stFormSubmitButton button p {color: #fff;}
.stButton button:hover {border-color: #4338CA; color: #4338CA;}
@keyframes rise {from {opacity: 0; translate: 0 16px;} to {opacity: 1; translate: 0 0;}}
@keyframes flow {from {background-position: 0% 50%;} to {background-position: 100% 50%;}}
@media (prefers-reduced-motion: no-preference) {
  .banner {background-size: 200% 200%; animation: rise .6s ease-out, flow 8s ease-in-out infinite alternate;}
  [data-testid="stForm"], [data-testid="stMetric"], [data-testid="stChatMessage"] {animation: rise .45s ease-out;}
  .stButton button, .stFormSubmitButton button {transition: translate .2s, box-shadow .2s;}
  .stButton button:hover, .stFormSubmitButton button:hover {translate: 0 -3px; box-shadow: 0 8px 18px rgba(67,56,202,.3);}
}
</style>"""

def style():
    st.markdown(CSS, unsafe_allow_html=True)

def banner(title, subtitle):
    # only pass fixed text here, never user input
    st.markdown(f'<div class="banner"><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)

def say(role, text):
    st.chat_message(role, avatar=BOT if role == "assistant" else USER).write(text)