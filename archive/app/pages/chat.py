import streamlit as st
from request import chat_with_agent, get_chat_history, get_agent, ChatMessage

st.set_page_config(layout="centered")

from libs.float import *
float_init(theme=False)

col1 = st.columns(1)
if col1[0].button("Trở về trang home"):
    st.session_state.chat_agent = None
    st.session_state.runtime_user_id = None
    st.switch_page("agents.py")
col1[0].float("left: 10%")

if 'chat_agent' not in st.session_state:
     # show warning alert
     st.switch_page("agents.py")
     
agent_id = st.session_state.chat_agent
user_id = st.session_state.runtime_user_id

agent = get_agent(agent_id=agent_id)

# -------- Main: Chat UI --------
st.title("Chat 💬")
list_chat = get_chat_history(user_id, agent_id)
st.session_state.messages = list_chat

for msg in st.session_state.messages:
    with st.chat_message(msg.role):
        if msg.role == 'user':
            st.markdown(f"**You**: {msg.content}")
        else:
            st.markdown(f"**{agent.name}**: {msg.content}")

# # -------- Typing Form --------
if prompt := st.chat_input("Nhập nội dung..."):
    st.session_state.messages.append(ChatMessage(role='user', content=prompt))
    
    with st.chat_message("user"):
        st.markdown(f"**You**: {prompt}")

    with st.chat_message("assistant"):
        response_area = st.empty()
        partial_response = ""

        try:
            for chunk in chat_with_agent(agent_id=agent_id, user_id=user_id , message=prompt):
                partial_response += chunk
                response_area.markdown(f"**{agent.name}**: {partial_response}▌")
            response_area.markdown(f"**{agent.name}**: {partial_response}")
        except Exception as e:
            response_area.markdown(f"**Error**: {str(e)}")
        st.session_state.messages.append(ChatMessage(role='assistant', content=partial_response))
