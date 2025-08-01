import streamlit as st
from streamlit_quill import st_quill
from request import get_roles, create_knowledge


st.title(f"Create knowledge")

name = st.text_input("Tên knowledge")
roles = get_roles()

role = st.selectbox(
    "Role",
    (roles),
)

content = st_quill()

cols = st.columns([5, 5])
    
if cols[0].button("Huỷ", use_container_width=True):
    st.switch_page("pages/knowledge.py")

if cols[1].button("Tạo", use_container_width=True):
    data = {
        'name': name,
        'role': role,
        'text': content,
    }
    res = create_knowledge(data)
    st.success(f"Tạo knowledge thành công")
    
    st.switch_page("pages/knowledge.py")