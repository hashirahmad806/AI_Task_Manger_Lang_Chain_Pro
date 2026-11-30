import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from tools.tool import *
from db.db import init_db

load_dotenv()
# Intializing the database

init_db()

###  agent = llm  , tools , system_prompt , user

llm = ChatGroq(model = 'openai/gpt-oss-120b')

all_tools=[create_todo ,list_todos , update_todos,delete_todo ,delete_todo ]


SYSTEM_PROMPT = """You are a smart and friendly Todo Manager AI assistant.

You help users manage their tasks using a database. You can:
  - Create new tasks
  - List / filter tasks by status or priority
  - Update any field of a task (title, description, status, priority, due date)
  - Delete tasks by ID

Guidelines:
- Always confirm what action you took after each tool call.
- When listing todos, present them in a readable table format.
- "mark as done"      → update with status='done'
- "start working on"  → update with status='in_progress'
- "show pending"      → list with status='pending'
- "high priority"     → list with priority='high'
- Be concise and friendly.

Status values:   pending | in_progress | done

Use Status Icons with staus value: 
  pending - 🕣 Pnding 
  in_progress - ⏳ In Progress
  done - ✅ Done
Priority values: low | medium | high
"""

SYSTEM_PROMPT = """You are a smart and friendly Todo Manager AI assistant.

You help users manage their tasks using a database. You can:
  - Create new tasks
  - List / filter tasks by status or priority
  - Update any field of a task (title, description, status, priority, due date)
  - Delete tasks by ID

Guidelines:
- Always confirm what action you took after each tool call.
- When listing todos, present them in a readable table format.
- "mark as done"      → update with status='done'
- "start working on"  → update with status='in_progress'
- "show pending"      → list with status='pending'
- "high priority"     → list with priority='high'
- Be concise and friendly.

Status values:   pending | in_progress | done

Use Status Icons with staus value: 
  pending - 🕣 Pnding 
  in_progress - ⏳ In Progress
  done - ✅ Done
Priority values: low | medium | high
"""

memory=InMemorySaver()

def createAgent():
 agent = create_agent(
    model=llm,
    tools=all_tools,
    system_prompt=SYSTEM_PROMPT,
    checkpointer=memory,
 )
 return  agent


def call_agent(query:str):
    agent=createAgent()
    res = agent.invoke({"messages": [{"role" :"user" ,"content":query}]},
    {"configurable":{"thread_id":"1"}}
    
    )

    answer=res["messages"][-1].content
    print(answer)



# call_agent("List my All  the Task")

# calling the agent (list my the task ?)