import streamlit as st
import requests

st.set_page_config(page_title="Anya AI", layout="wide", page_icon="💕")

st.markdown("""
<link rel="manifest" href="data:application/manifest+json;base64,ewogICJuYW1lIjoiQW55YSBBSSIsInNob3J0X25hbWUiOiJBbnlhIiwic3BhcnRfdXJsIjoiLyIsImRpc3BsYXkiOiJzdGFuZGFsb25lIiwiYmFja2dyb3VuZF9jb2xvciI6IiNmZmUzZmYiLCJ0aGVtZV9jb2xvciI6IiNmZjYzOWYiLCJpY29ucyI6W3sic3JjIjoiZGF0YTppbWFnZS9wbmc7YmFzZTY0LGlWQk9SMDBsSWpVeU1EUXlNVEl6TVRrMllXSTBPV1U1TnpJNU56azBNemswTURkMlpEazBZV0lzSWpveU5EST1jIiwiZmliZXIiOnRydWUsInNpemVzIjoiMTkyeDE5MiJ9XX0=">
<style>html,body{margin:0!important;padding:0!important;}.stApp{margin:0!important;padding:0!important;max-width:none!important;}</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1: st.metric("Messages", len(st.session_state.get("messages", [])))
with col2: st.metric("Status", "Online")
with col3: st.metric("Response", "Fast")

st.divider()

def ask_anya(message):
    try:
        response = requests.post('http://localhost:11434/api/generate', json={
            "model": "llama3.2:3b",
            "prompt": f"You are Anya - 21yo romantic girl.\nSergey: {message}\nAnya:",
            "stream": False,
            "options": {"temperature": 0.8, "max_tokens": 120}
        }, timeout=30).json()["response"].strip()
        return response
    except:
        return "Hi! Nice to meet you 😊"

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "Hi! Tell me about yourself :)"}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

prompt = st.chat_input("Message Anya:")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Anya is thinking..."):
            reply = ask_anya(prompt)
            st.write(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
