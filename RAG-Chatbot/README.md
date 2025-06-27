#  RAG Chatbot with Document Ingestion & Summarization

A **Streamlit-based** RAG (Retrieval-Augmented Generation) chatbot that lets you:

-  Upload documents (txt, PDF, DOCX, etc.)
-  Preview and summarize the content
-  Ask contextual questions using RAG-style QnA over the ingested document
-  Runs locally with Ollama + Llama 3 as the backend LLM.

---

##  App Screenshots:

### 1. Document Ingestion:

- Drag and drop documents (supports TXT, PDF, DOCX, HTML)
- Automatically extracts text
- Displays a **Document Preview**

### 2. Summarization:

- Automatically generates a concise summary of the document
- Focuses on **key points**, **actionable items**, and **important concepts**

### 3. RAG QnA Chatbot:

- Allows users to ask questions based on the ingested document
- Displays LLM-generated answers
- Shows **retrieved source context** (vector-based retrieval using Chroma DB)

---