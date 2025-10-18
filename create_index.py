
# loading your documents


from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import CharacterTextSplitter

import streamlit as st

loader = TextLoader("discordchat.txt", encoding="utf-8")
documents = loader.load()


# chunking strategy
text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
docs = text_splitter.split_documents(documents)



import os
os.environ['OPENAI_API_KEY'] =  st.secrets["OPENAI_API_KEY"]



embeddings = OpenAIEmbeddings()
db = FAISS.from_documents(docs, embeddings)


db.save_local("discord_index")
