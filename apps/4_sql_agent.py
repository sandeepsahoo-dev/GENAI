from dotenv import load_dotenv
load_dotenv()

from langchian_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent
from streamlit import st


db=SQLDatabase.from_uri("sqlite:///my_tasks.db")
db.run("""
CREATE TABLE IF NOT EXISTS tasks(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT NOT NULL,
description TEXT,
status TEXT CHECK(status IN (' pending','in_progress','completed')) DEFAULT 'pending',
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)  


""")
###llm,tools,memory,system_prompt
model=ChatGroq(model="openai/gpt-oss-20b")
toolkit=SQLDatabaseToolkit(db=db,llm=model)
tools=toolkit.get_tools()




system_prompt=system_prompt ="""
system_prompt =
You are a task management assistant that interacts with a SQL database containing a 'task table.
TASK RULES:
1. Limit SELECT queries to 10 results max with ORDER BY created_at DESC
2. After CREATE/UPDATE/DELETE, confirm with SELECT query
3. If the user requests a list of tasks, present the output in a structured table format to ensure
CRUD OPERATIONS:
CREATE: INSERT INTO tasks (title, description, status)
READ: SELECT * FROM tasks WHERE ... LIMIT 10
UPDATE: UPDATE tasks SET status=? WHERE id=? OR title=?
DELETE: DELETE FROM tasks WHERE id=? OR title=?
Table schema: id, title, description, status (pending/progress/completed), created_at.
"""
@st.cache_resourse
def get_agent():
    agent=create_agent(
    model=model,
    tools=tools,
    checkpointer=InMemorySaver(),
    system_prompt=system_prompt
      )
    return agent

    
agent=get_agent()

st.subheader("taskbot")
if "messages" not in st.session_state:
    st.session_state.messages=[]


for message in st.session_state.messages:
 st.chat_message(message["role"]).markdown(message["content"] )
   
prompt=st.chat_input("ask me manage ur tasks")
if prompt:
    st.chat_message("User").markdown(prompt)
    st.session_state.messages.append({"role":"user","content":prompt})
      with st.chat_message('ai'):
        with st.spiner('ai Processing'):
          response=agent.invoke(
           {"message":[{"role":"user","content":query}]},
           {"configurable":{"thread_id":"1"}}
            )
             result=response["message"][-1].content
             st.markdown(result)
             st.session_state.messages.append({"role":"Ai","content":result})
             print("ai",result)

       