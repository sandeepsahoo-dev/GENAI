from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
from langchain_community.utilities import GoogleBooksAPIWrapper
from langchain.agents import create_agent
from langchain.checkpoint.memory import MemorySaver
import streamlit as st


llm=ChatGroq(model="openai/gpt-oss-20b",streaming=True)
search=GoogleBooksAPIWrapper()
tools=[search.run]

if "memory" not in st.session_state:
 st.session_state.memory=MemorySaver()
 st.session_state.history= [{"role":"user", "content":"query"},{"role":"AI", "content":"answer"}]


agent=create_agent(
    model=llm,
    tools=tools,
    checkpointer=st.session_state.memory,
    system_prompt=" you are a agent and u can search anything from google"
)


st.subheader("Quickanswer- Answer at the speed of thought`")

for  message in st.session_state.history:
  role=message["role"]
  content=message["content"]
  st.chat_message(role).markdown(content)

query=st.chat_input("Ask anythings")

if query:
  st.chat_message("user").markdown(query)
  st.session_state.history.append({"role":"user", "content":query},)

response=agent.stream(
    {"message":[{"role":"user", "content":query}]},
     {"configurable":{"thread_id":"1"}}
     stream_mode="message"
     )

  ai_container=st.chat_message("ai")
  with ai_container:
   space=st.empty()
   message=""
   for chunk in response:
     message=message+chunk[0].content
     space.write(message)
     st.session_state.history.append({"role":"AI", "content":answer},)
