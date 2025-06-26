import streamlit as st
from langchain_community.llms import Ollama
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA

st.set_page_config(page_title="🧠 Local RAG Chatbot", page_icon="🤖")
st.title("🧠 Ask Your Data (Locally with Ollama + Llama3)")

query = st.text_input("Ask something from your knowledge base:")

if query:
    with st.spinner("Thinking..."):

        # Load your vector DB
        embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        vectorstore = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)

        # Use Ollama LLM
        llm = Ollama(model="llama3")

        # Connect LLM to retriever
        qa_chain = RetrievalQA.from_chain_type(llm=llm, retriever=vectorstore.as_retriever())

        # Ask and answer
        answer = qa_chain.run(query)

        st.success("Done!")
        st.write("🤖", answer)
