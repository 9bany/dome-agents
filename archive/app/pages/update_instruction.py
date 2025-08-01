import streamlit as st
from request import *

st.set_page_config(layout="centered")

st.title("Edit instruction")

if 'editing_instruction' not in st.session_state:
    st.switch_page("agents.py")

instruction_id = st.session_state.editing_instruction
roles = get_roles()

instruction = get_instruction_by_id(instruction_id)
tmp = str(instruction.instructions)

def _update_instruction():
    instructions = st.text_area("Instructions", value=instruction.instructions, height=100+int(len(tmp)/3))
    cols = st.columns([5, 5])
        
    if cols[0].button("Huỷ", use_container_width=True):
        st.session_state['editing_instruction'] = ''
        st.switch_page("pages/instruction.py")
    
    if cols[1].button("Lưu", use_container_width=True):
        payload = {
            "role": instruction.role,
            "instructions": instructions,
        }
        res = update_instruction(instruction_id, payload)
        st.success(f"Tạo instruction thành công")
        st.switch_page("pages/instruction.py")

_update_instruction()