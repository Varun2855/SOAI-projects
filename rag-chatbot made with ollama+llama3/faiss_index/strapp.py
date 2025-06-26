import streamlit as st

st.title("Simple Chat with LLM")

user_input = st.text_input("Your message:")

if user_input:
    st.write("You said:", user_input)