# I want a function that takes in a question related to our course and returns an answer



def gen_reply(query, db):

    import streamlit as st
    from langchain_community.vectorstores import FAISS
    from langchain_openai import OpenAIEmbeddings
    from langchain_openai import ChatOpenAI
    import os


    os.environ['OPENAI_API_KEY'] =  st.secrets["OPENAI_API_KEY"]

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


    return response

# resp = gen_reply("What is the link for the instructor feedback survey")

# print(resp)

    