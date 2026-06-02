#Importing Libraries:
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

## Calling environment variables:
os.environ["OpenAi_API_KEY"]=os.getenv("OpenAi_API_KEY")
os.environ["Langchain_API_KEY"]=os.getenv("Langchain_API_KEY")
os.environ["Langchain_Tracking_V2"]="True"

#creating Chatbot:
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a good assistant. Provide response to the user's query"),
        ("user","Question:{question}")
    ]
)

#Streamlit framework:
st.title("Q&A Chatbot using langChain and OpenAI API")
input_text=st.text_input("Search your query here:")

#OpenAI LLM call:
llm = ChatOpenAI(model="gpt-3.5-turbo")
output_parsar = StrOutputParser()

#Chain:
chain = prompt|llm|output_parsar

if input_text:
    st.write(chain.invoke({'question':input_text}))