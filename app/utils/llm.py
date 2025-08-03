from dotenv import load_dotenv
load_dotenv()
# from langchain_groq import ChatGroq

import os
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o-mini",  # replace with your desired model
   
)
# llm = ChatGroq(model = "deepseek-r1-distill-llama-70b")




