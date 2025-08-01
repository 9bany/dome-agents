import streamlit as st
import os
import base64
from openai import OpenAI
from request import ChatMessage
from request import chat_with_agent_v2, get_agent

st.set_page_config(layout="centered")

from libs.float import *
float_init(theme=False)

def encode_image(uploaded_file):
    return base64.b64encode(uploaded_file.read()).decode('utf-8')

col1 = st.columns(1)
if col1[0].button("Trở về trang home"):
    st.session_state.chat_agent = None
    st.session_state.runtime_user_id = None
    st.switch_page("agents.py")
col1[0].float("left: 10%")

if 'chat_agent' not in st.session_state:
     # show warning alert
     st.switch_page("agents.py")
if 'uploaded_images_base64' not in st.session_state:
    st.session_state.uploaded_images_base64 = []

agent_id = st.session_state.chat_agent
user_id = st.session_state.runtime_user_id
agent = get_agent(agent_id=agent_id)

st.title("💬 Agent Phân Tích Biểu Đồ")

st.markdown("### 📂 Tải lên nhiều biểu đồ")
uploaded_files = st.file_uploader("Chọn ảnh", type=["jpg", "jpeg", "png"], accept_multiple_files=True)
if uploaded_files:
    for img in uploaded_files:
        base64_img = encode_image(img)
        st.session_state.uploaded_images_base64.append(base64_img)

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        if msg['role'] == "user":
            st.markdown(f"**You**: {msg['content']}")
        else:    
            st.markdown(f"**{agent.name}**: {msg['content']}")

user_input = st.chat_input("Nhập nội dung...")
if user_input:

    with st.chat_message("user"):
        st.markdown(f"**You**: {user_input}")

    with st.chat_message("assistant"):
        response_area = st.empty()
        partial_response = ""

        try:
            for chunk in chat_with_agent_v2(agent_id=agent_id, user_id=user_id , messages=st.session_state.messages, images=[], user_input=user_input):
                partial_response += chunk
                response_area.markdown(f"**{agent.name}**: {partial_response}▌")
            response_area.markdown(f"**{agent.name}**: {partial_response}")
        except Exception as e:
            response_area.markdown(f"**Error**: {str(e)}")
        s = ChatMessage(role='assistant', content=partial_response)

        user_msg = ChatMessage(role="user", content=user_input)
        st.session_state.messages.append({
            "role": user_msg.role,
            "content": user_msg.content
        })
        
        st.session_state.messages.append({
            "role": s.role,
            "content": s.content
        })

