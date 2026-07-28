from langchain_google_genai import GoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
import os

import streamlit as st


model = GoogleGenerativeAI(
    model="gemini-3.6-flash",
    api_key= os.getenv('API_KEY')
)

name = st.text_input("Enter your name: ")

if 'history' not in st.session_state:
    st.session_state.history = []   # This should be created in the session state

history = []


question = st.text_input("\nYou: ")


prompt = f"""
You are a chatbot for ABC's Bakery.

Menu:
1. Bun Butter Jam - Rs.40
2. Samosa - Rs.20
3. Gulab Jamon - Rs.20

Rules:
- Address the customer as Sir if the name is male.
- Address the customer as Madam if the name is female.
- Answer only bakery-related questions.
- If the question is not bakery-related, reply exactly:
I don't know.

Conversation History:
{st.session_state.history}

Customer Name:
{name}

Customer Question:
{question}
"""
if st.button('Submit'):
    response = model.invoke(prompt)

    st.write("\nBot:", response)
    temp = {'user': question, 'bot': response}
    st.session_state.history.append(temp)
