import streamlit as st
from request import *

st.set_page_config(layout="centered")

st.title("✨ Tạo Instruction Mới")

roles = get_roles()

def _create_instruction():
    role = st.selectbox(
        "Role",
        (roles),
    )
    instructions = st.text_area("Instructions", height=200)

    cols = st.columns([5, 5])
        
    if cols[0].button("Huỷ", use_container_width=True):
        st.switch_page("agents.py")
    
    if cols[1].button("Lưu", use_container_width=True):
        payload = {
            "role": role,
            "instructions": instructions,
        }
        res = create_instruction(payload)
        st.success(f"Tạo instruction thành công")
        st.switch_page("agents.py")

_create_instruction()