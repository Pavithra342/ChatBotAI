import os
import json
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
import pdfplumber
from docx import Document

load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

HISTORY_FILE = "chat_history.json"

st.set_page_config(page_title="ChatbotAI", page_icon="💬", layout="wide")

st.markdown("""
<style>
body { background:#0f1117; color:#e5e7eb; font-family:'Segoe UI'; }
.chat { max-width:85%; padding:14px; border-radius:14px; margin-bottom:10px; }
.user { background:#1f2937; margin-left:auto; }
.bot { background:#111827; border:1px solid #1f2937; }
input { background:#111827 !important; color:white !important; }
</style>
""", unsafe_allow_html=True)

def save_chats():
    with open(HISTORY_FILE, "w") as f:
        json.dump(st.session_state.chats, f)

def load_chats():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return None

if "chats" not in st.session_state:
    st.session_state.chats = load_chats() or [
        {"id": 1, "title": "New Chat", "messages": []}
    ]

def current_chat():
    return st.session_state.chats[0]

st.sidebar.title("ChatbotAI")
st.sidebar.caption("AI Chat Assistant")

if st.sidebar.button("➕ New Chat"):
    st.session_state.chats.insert(
        0,
        {
            "id": max(c["id"] for c in st.session_state.chats) + 1,
            "title": "New Chat",
            "messages": []
        }
    )
    save_chats()
    st.rerun()

st.sidebar.markdown("### 💬 Chats")

for chat in list(st.session_state.chats):
    col1, col2 = st.sidebar.columns([4, 1])
    with col1:
        if st.button(chat["title"][:22], key=f"open_{chat['id']}"):
            st.session_state.chats.remove(chat)
            st.session_state.chats.insert(0, chat)
            save_chats()
            st.rerun()
    with col2:
        if st.button("🗑", key=f"del_{chat['id']}"):
            st.session_state.chats.remove(chat)
            if not st.session_state.chats:
                st.session_state.chats.append(
                    {"id": 1, "title": "New Chat", "messages": []}
                )
            save_chats()
            st.rerun()

chat = current_chat()

st.title("💬 ChatbotAI")
st.caption("ChatGPT-style AI assistant")

for msg in chat["messages"]:
    cls = "user" if msg["role"] == "user" else "bot"
    st.markdown(
        f"<div class='chat {cls}'>"
        f"{'🧑‍💻' if msg['role']=='user' else '🤖'} {msg['content']}"
        f"</div>",
        unsafe_allow_html=True
    )

with st.form("chat_form", clear_on_submit=True):
    c1, c2, c3 = st.columns([7, 1, 1])
    with c1:
        user_input = st.text_input("", placeholder="Message ChatbotAI...")
    with c2:
        uploaded_file = st.file_uploader("📎", type=["txt", "pdf", "docx"], label_visibility="collapsed")
    with c3:
        send = st.form_submit_button("Send")

if send and user_input:
    file_text = ""

    if uploaded_file:
        if uploaded_file.type == "text/plain":
            file_text = uploaded_file.read().decode("utf-8")
        elif uploaded_file.type == "application/pdf":
            with pdfplumber.open(uploaded_file) as pdf:
                file_text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        elif uploaded_file.type.endswith("document"):
            doc = Document(uploaded_file)
            file_text = "\n".join(p.text for p in doc.paragraphs)

    chat["messages"].append({"role": "user", "content": user_input})

    if chat["title"] == "New Chat":
        chat["title"] = user_input[:30]

    messages = [{"role": "system", "content": "You are ChatbotAI, a helpful AI assistant."}]

    if file_text:
        messages.append({"role": "user", "content": file_text[:3000]})

    messages += chat["messages"]

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages
    )

    chat["messages"].append(
        {"role": "assistant", "content": response.choices[0].message.content}
    )

    save_chats()
    st.rerun()
