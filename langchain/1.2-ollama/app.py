import os
from dotenv import load_dotenv

from langchain_ollama import OllamaLLM
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()  # reads keys from the .env file in the project root (see .env.example)

## Langsmith Tracking (optional): only switched on when LANGCHAIN_API_KEY is set
if os.getenv("LANGCHAIN_API_KEY"):
    os.environ["LANGCHAIN_TRACING_V2"]="true"
    os.environ.setdefault("LANGCHAIN_PROJECT","gen-ai-learning")

MODEL_NAME = "gemma:2b"

## Prompt Template
prompt=ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please respond to the question asked"),
        ("user","Question:{question}")
    ]
)

## streamlit framework
st.title("Langchain Demo With Gemma Model")
input_text=st.text_input("What question you have in mind?")


## Ollama Gemma model (runs locally through the Ollama app)
llm=OllamaLLM(model=MODEL_NAME)
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    try:
        st.write(chain.invoke({"question":input_text}))
    except Exception as e:
        # Most common causes: Ollama app not installed/running, or the model not downloaded yet
        st.error(
            f"Could not get an answer from Ollama model '{MODEL_NAME}'.\n\n"
            f"1. Install Ollama from https://ollama.com and make sure it is running\n"
            f"2. Download the model once: `ollama pull {MODEL_NAME}`\n\n"
            f"Details: {e}"
        )
