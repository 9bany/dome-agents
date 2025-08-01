import streamlit as st
from streamlit_quill import st_quill
from request import get_knowledge_by_name, update_knowledge, get_roles

roles = get_roles()

if 'editing_knowledge' not in st.session_state:
     # show warning alert
     st.switch_page("pages/knowledge.py")
     
knowledge_name = st.session_state['editing_knowledge']

st.title(f"Update knowledge: {knowledge_name}")
knowledge = get_knowledge_by_name(knowledge_name)

name = st.text_input("Tên knowledge", value= knowledge.name)

role = st.selectbox(
    "Role",
    (roles),
)

content = st_quill(value=knowledge.text)

cols = st.columns([5, 5])
    
if cols[0].button("Huỷ", use_container_width=True):
    st.session_state['editing_knowledge'] = ''
    st.switch_page("pages/knowledge.py")

if cols[1].button("Lưu", use_container_width=True):
    data = {
        'text': content,
    }
    res = update_knowledge(knowledge_name, data)
    st.success(f"Update knowledge thành công")
    
    st.session_state['editing_knowledge'] = ''
    st.switch_page("pages/knowledge.py")