#streamlit+lingchain+ollama(LLM-gemma2:2b model)
#import required libraries

import os
import streamlit as st

#import python built in os module

from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#step 1: create prompt template
#This define how AI should behave and how it recieves user input

prompt = ChatPromptTemplate.from_messages(
    (
      #system message defines AI behaviour
      ("system","You are a helpful assistant. please respond clearly to the question asked."),
      #user message contains placeholder {question}
      ("user","Question :{question}")
    )
)

#step 2: streamlit app UI

#app title
st.title("langchain demo with gemma model(ollama)")

#text input-box for user question
input_txt = st.text_input("What question do you have in your mind?")

#step3: load ollama model

#load local gemma model
LLM = Ollama(model="gemma2:2b")

#condition- convert output model to string
output_parser = StrOutputParser()

#create langchain pipeline (prompt --> model --> output_parser)
chain = prompt | LLM | output_parser

#step4: run the model when user inputs the question
if input_txt : 
    response = chain.invoke({"question":input_txt})
    st.write(response)