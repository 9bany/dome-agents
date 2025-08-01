import streamlit as st
from request import create_agent, get_roles, get_knowledges, get_agent, update_agent

st.set_page_config(layout="centered")

st.title("Edit agent")

if 'agent_editing' not in st.session_state:
    st.switch_page("agents.py")

agent_id = st.session_state.agent_editing
roles = get_roles()
models = ['gpt-4o-mini', 'gpt-4.1-mini']
knowledges = get_knowledges()
agent = get_agent(agent_id)

def _update_agent():
    
    name = st.text_input("Tên agent", value=agent.name)
    description = st.text_input("Mô tả", value=agent.description)
    vibe = st.text_input("Vibe", value=agent.vibe)
    PIC = st.text_input("PIC", value=agent.pic)

    role = st.selectbox(
        "Role",
        (roles),
    )
    model = st.selectbox(
        "Model",
        (models),
    )

    instructions = st.text_area("Instructions", value=agent.instructions, height=200)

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
        res = update_agent(agent_id, payload)
        st.success(f"Tạo agent thành công: {res.get('id', name)}")
        st.switch_page("agents.py")
        
_update_agent()