import streamlit as st
import requests
from streamlit_extras.add_vertical_space import add_vertical_space

BACKEND_URL = "http://localhost:8000/ask"

# --- Page config ---
st.set_page_config(page_title="CogniCare", layout="wide", page_icon="🧠")

# --- Sidebar ---
st.sidebar.image("https://img.icons8.com/color/96/brain.png", width=64)
st.sidebar.title("CogniCare")
st.sidebar.markdown("""
**A Mental Health Therapist Agent**

- Confidential & Secure
- Powered by AI
- Get support anytime

---
*Developed with ❤️ using Streamlit*
""")

# --- Main Title ---
st.markdown("""
<h1 style='font-size:2.5rem; color:#fff; font-weight:700;'>🧠 CogniCare</h1>
<h3 style='color:#8ecae6; font-weight:600;'>A <span style='color:#219ebc;'>Mental Health Therapist Agent</span></h3>
""", unsafe_allow_html=True)
add_vertical_space(1)

# --- Chat History State ---
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- Chat Display ---
chat_container = st.container()
with chat_container:
    for msg in st.session_state.chat_history:
        if msg["role"] == "user":
            st.markdown(f"""
            <div style='background:#22223b; color:#f2e9e4; padding:12px 18px; border-radius:18px; margin-bottom:8px; align-self:flex-end; max-width:70%; margin-left:auto;'>
                <b>You:</b> {msg['content']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div style='background:#8ecae6; color:#023047; padding:12px 18px; border-radius:18px; margin-bottom:8px; max-width:70%; margin-right:auto;'>
                <b>CogniCare:</b> {msg['content']}
            </div>
            """, unsafe_allow_html=True)

# --- User Input Section (replaces st.chat_input) ---
with st.form(key='chat_form', clear_on_submit=True):
    user_input = st.text_input("What's on your mind today?", key="user_input")
    submit_button = st.form_submit_button("Send")

if submit_button and user_input:
    st.session_state.chat_history.append({"role": "user", "content": user_input})
    response = requests.post(BACKEND_URL, json={"message": user_input})
    st.session_state.chat_history.append({
        "role": "assistant",
        "content": f'{response.json()["response"]} <br><span style="font-size:0.9em;color:#888;">Using TOOL: [{response.json()["tool_called"]}]</span>'
    })
    st.rerun()

# --- Footer ---
st.markdown("""
---
<center style='color:#888;'>© 2025 CogniCare | For support, contact <a href='mailto:Ritik1704@gmail.com'>Ritik1704@gmail.com</a></center>
""", unsafe_allow_html=True)