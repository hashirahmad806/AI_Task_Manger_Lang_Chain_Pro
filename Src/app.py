from agents.agent import  createAgent
import streamlit as st

if "agent" not in st.session_state :
    st.session_state.agent = createAgent()

if "messages" not in  st.session_state :
    st.session_state.messages=[]


# here can do on thing if user 

for msg in st.session_state.messages:
    role =msg['role']
    content= msg['content']
    st.chat_message(role).markdown(content)


query = st.chat_input("Manage your  ....")

if query :
    st.chat_message("user").markdown(query)

    st.session_state.messages.append({"role" :"user" ,"content":query})
    
    res = st.session_state.agent.invoke({"messages": [{"role" :"user" ,"content":query}]},
    {"configurable":{"thread_id":"1"}}
    
    )

    answer=res["messages"][-1].content
    # Here we can the ai messages to the  History  which is given by Ai  To the  User
    st.session_state.messages.append({"role" :"ai" ,"content":answer})

    # print(answer)
    st.chat_message("ai").markdown(answer)

