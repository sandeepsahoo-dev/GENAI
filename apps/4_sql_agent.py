from dotenv import load_dotenv
load_dotenv()

from langchian_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit

db=SQLDatabase.from_uri("sqlite:///my_tasks.db")
print("DB created success")