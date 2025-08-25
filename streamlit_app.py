import streamlit as st
from sidebar import display_sidebar
from chat_interface import display_chat_interface

st.title("gemini BOT")

# Initialize session state variables
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    st.session_state.session_id = None

if "model" not in st.session_state:
    st.session_state.model = "gemini-2.0-flash"

# Display the sidebar
display_sidebar()

# Display the chat interface
display_chat_interface()

# Custom CSS to hide the hamburger menu and header
hide_menu_style = """
    <style>
    #MainMenu {visibility: hidden;}
    header[data-testid="stHeader"] {visibility: hidden;}
    </style>
"""
# Inject the CSS into the app
st.markdown(hide_menu_style, unsafe_allow_html=True)