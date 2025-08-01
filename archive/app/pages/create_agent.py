import streamlit as st
from request import create_agent, get_roles, get_knowledges

st.set_page_config(layout="centered")

st.title("✨ Tạo Agent Mới")

roles = get_roles()
models = ['gpt-4o-mini', 'gpt-4.1-mini']
knowledges = get_knowledges()

def _create_agent(): 
    
    name = st.text_input("Tên agent")
    description = st.text_input("Mô tả")
    vibe = st.text_input("Vibe")
    PIC = st.text_input("PIC")

    role = st.selectbox(
        "Role",
        (roles),
    )

    model = st.selectbox(
        "Model",
        (models),
    )

    instructions = st.text_area("Instructions", height=100)

    knowledge = st.selectbox(
        "Knowledge",
        ([el.name for el in knowledges]),
    )

    cols = st.columns([5, 5])
        
    if cols[0].button("Huỷ", use_container_width=True):
        st.switch_page("agents.py")
    
    if cols[1].button("Lưu", use_container_width=True):
        if not name:
            st.warning("Tên agent không được trống")
            return
        payload = {
            "name": name,
            "description": description,
            "role": role,
            "model": model,
            "instructions": instructions,
            "vibe": vibe,
            "knowledge_name": knowledge,
            "pic": PIC,
        }
        res = create_agent(payload)
        st.success(f"Tạo agent thành công: {res.get('id', name)}")
        st.switch_page("agents.py")
        
_create_agent()