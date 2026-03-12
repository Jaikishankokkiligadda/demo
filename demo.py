from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM
import streamlit as st

st.title("Indian Lawyer Assistant")

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert Indian law assistant..."),
    ("user", "Question:{question}")
])

llm = OllamaLLM(model="llama2")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

input_text = st.text_input("Enter your legal question:")

if input_text:
    result = chain.invoke({"question": input_text})
    st.write(result)