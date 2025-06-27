
# RAG Chatbot (Ollama + Llama 3)

This project is a Retrieval-Augmented Generation (RAG) based chatbot built using **Ollama**, **Llama 3**, and **LangChain**.  
It uses a **local Chroma vector store** for document embeddings and **Streamlit** for the frontend.

---

## 📂 Project Structure

```
RAG-Chatbot/
├── .venv/                   # Python virtual environment (not tracked in Git)
├── __pycache__/             # Python cache files (not tracked)
├── chroma/                  # Local Chroma DB folder (stores vector index)
├── pages/
├── main.py
├── requirements.txt
├── create_venv.bat
├── data.txt
└── .gitignore
```

---

## 🚀 Setup Instructions

### 1. Create Virtual Environment:

```bash
python -m venv .venv
```

Then activate:

- On Windows:
```bash
.\.venv\Scriptsctivate
```

- On Linux/Mac:
```bash
source .venv/bin/activate
```

---

### 2. Install Requirements:

```bash
pip install -r requirements.txt
```

---

### 3. Start Ollama (if not already running):

```bash
ollama run llama3
```

Make sure Ollama server is running locally.

---

### 4. Run the Chatbot (Streamlit app):

```bash
streamlit run main.py
```

---

## 🗃️ Notes:

- **`.venv`**, **`__pycache__`**, and **Chroma DB folders** are intentionally ignored from Git.
- You'll need to generate your local Chroma index by running the data ingestion process in the app.

---

## ✨ Features:

- Retrieval-Augmented QA over your documents
- Local LLM (Llama 3 via Ollama)
- Streamlit Web UI

---

## ✅ Author

Varun Pendyala
