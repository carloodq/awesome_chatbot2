# this will import the function and implement a simple interface to ask a question


import streamlit as st

from utils import gen_reply


import streamlit as st
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_openai import ChatOpenAI
import os

os.environ['OPENAI_API_KEY'] =  st.secrets["OPENAI_API_KEY"]

@st.cache_resource
def load_faiss_index():
    from langchain_community.vectorstores import FAISS
    from langchain_openai import OpenAIEmbeddings
    from langchain_openai import ChatOpenAI
    import os
    os.environ['OPENAI_API_KEY'] =  st.secrets["OPENAI_API_KEY"]
    embeddings = OpenAIEmbeddings()
    db = FAISS.load_local(
    "discord_index",
    embeddings=embeddings,
    allow_dangerous_deserialization=True  # needed for pickle files
)
    return db


# Load once, cached between reruns
db = load_faiss_index()

# Streamlit UI
st.title("Discord assistant")

# Text input
query = st.text_input("Enter your message:")

# Button
if st.button("Generate Reply"):
    if query.strip():
        #response = gen_reply(user_input, db)

        docs = db.similarity_search(query)
        context = str([i.page_content for i in docs])
        model = ChatOpenAI(model="gpt-4o", temperature=0)
        mymex =     [
            ("system", "You are a helpful AI bot."),
            ("human", f'''Respond to the following question only based on the context provided
            
            Context: {context}
            
            Questions {query}''')
        ]
        response = model.invoke(mymex).content

        st.write(response)
    else:
        st.warning("Please enter some text first!")
