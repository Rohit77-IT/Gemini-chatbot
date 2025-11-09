from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY")) #type: ignore

#Function to load Gemini pro model and get response
model=genai.GenerativeModel("gemini-2.5-flash") #type: ignore
chat = model.start_chat(history=[])

def get_gemini_response(question): #type: ignore
    response = chat.send_message(question,stream=True) #type: ignore
    return response

# Initialize the streamlit app

st.set_page_config(page_title="Q&A Demo")

st.header("Gemini LLM Application")

# Initialize session state for chat history if it doesn't exist
if'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []

input = st.text_input("Input:" , key="input")
submit = st.button("Ask the question")

if submit and input:
    response = get_gemini_response(input)
    # Add user query and response to session chat history
    st.session_state['chat_history'].append(("you",input))
    st.subheader("The response is: ")
    for chunk in response:
        st.write(chunk.text)
        st.session_state['chat_history'].append(("Bot",chunk.text))
    st.subheader("The chat history is")

    for role,text in st.session_state['chat_history']:
        st.write(f"{role}: {text}")
 