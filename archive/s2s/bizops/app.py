import streamlit as st
from request import (
    chat_with_agent, 
    get_chat_history, 
    get_agent, 
    ChatMessage,
    create_session,
    get_sessions
)

import datetime

st.set_page_config(layout="centered")
     
agent_id = 2
user_id = 1001

if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'selected_session' not in st.session_state:
    st.session_state.selected_session = 0

sessions = get_sessions(user_id=user_id)

st.sidebar.markdown("### chats")
if st.sidebar.button("➕ New chat", use_container_width=True):
    st.session_state.pop("selected_session", None)
    st.session_state.pop("messages", None)
    st.rerun()


for s in sessions:
    label = f"{s['title']}"
    if st.sidebar.button(label, key=s['id'], use_container_width=True):
        st.session_state.selected_session = s["id"]
        list_chat = get_chat_history(user_id, agent_id, s["id"])
        st.session_state.messages = list_chat

agent = get_agent(agent_id=agent_id)

st.title("## BisOps AI")

for msg in st.session_state.messages:
    with st.chat_message(msg.role):
        if msg.role == 'user':
            st.markdown(f"**You**: {msg.content}")
        else:
            st.markdown(f"**{agent.name}**: {msg.content}")

if prompt := st.chat_input("Nhập nội dung..."):
    session = None
    if st.session_state.selected_session == 0:
        session = create_session(user_id=user_id, title=prompt)
        st.session_state.selected_session = session["id"]
    st.session_state.messages.append(ChatMessage(role='user', content=prompt))
    
    with st.chat_message("user"):
        st.markdown(f"**You**: {prompt}")

    with st.chat_message("assistant"):
        response_area = st.empty()
        partial_response = ""

        try:
            for chunk in chat_with_agent(agent_id=agent_id, session_id=st.session_state.selected_session, user_id=user_id , message=prompt):
                partial_response += chunk
                response_area.markdown(f"**{agent.name}**: {partial_response}▌")
            response_area.markdown(f"**{agent.name}**: {partial_response}")
        except Exception as e:
            response_area.markdown(f"**Error**: {str(e)}")
        st.session_state.messages.append(ChatMessage(role='assistant', content=partial_response))
