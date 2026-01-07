# ChatbotAI 🤖

ChatbotAI is a ChatGPT-style AI chatbot built using **Python** and **Streamlit**, powered by **Groq’s LLaMA language model**.  
It provides real-time conversational responses, supports file uploads for document-based queries, and maintains persistent chat history.

---

## ✨ Features

- 💬 ChatGPT-style conversational interface
- 📂 Upload and analyze files (TXT, PDF, DOCX)
- 🗂 Multi-chat support with delete option
- 💾 Persistent chat history (saved locally)
- 🌙 Modern dark UI inspired by ChatGPT
- ⚡ Fast responses using Groq LLaMA model
- 🔐 Secure API key handling using environment variables

---

## 🧠 How It Works

1. User enters a message or uploads a document
2. Uploaded files are read and converted into text
3. The text is sent as context along with the user query
4. Groq’s LLaMA model generates an intelligent response
5. Chat history is stored locally and restored on refresh

---

## 🛠 Tech Stack

- **Language:** Python  
- **Frontend:** Streamlit  
- **LLM:** Groq API (LLaMA-3.3-70B)  
- **File Processing:** pdfplumber, python-docx  
- **Storage:** JSON (local persistence)  
- **UI Styling:** Custom HTML/CSS  

---