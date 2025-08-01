import streamlit as st
from request import get_agents, get_users

# Initialization
if 'chat_agent' not in st.session_state:
    st.session_state['chat_agent'] = None

if 'agent_editing' not in st.session_state:
    st.session_state['agent_editing'] = None

if 'runtime_user_id' not in st.session_state:
    st.session_state['runtime_user_id'] = 1001

st.set_page_config(layout="wide")

agents = get_agents()
users = get_users()

def updateUser():
    user_selected = st.session_state.selection
    for u in users:
        if user_selected == u.user_name:
            st.session_state.runtime_user_id = u.user_id

selection = st.selectbox(
    "### Chọn user",
    options=([u.user_name for u in users]),
    on_change=updateUser,
    index=None,
    placeholder="Select a user",
    key="selection"
)

st.markdown("#### Knowledges")
if st.button("Xem Knowledges"):
    st.switch_page("pages/knowledge.py")

st.markdown("#### Global Instructions")
if st.button("Xem Instructions"):
    st.switch_page("pages/instruction.py")

st.markdown("#### Agents")
if st.button("Create"):
    st.switch_page("pages/create_agent.py")

st.title("Danh sách agents")

colms = st.columns((1, 2, 2, 2, 2, 2, 2, 2))
fields = ['Name', 'Description', 'Role', 'Instructions', 'Vibe', 'PIC', 'Model', 'Actions']
for col, field_name in zip(colms, fields):
    col.write(f"##### **{field_name}**")

for index, el in enumerate(agents):
    st.markdown("""---""")
    col1, col2, col3, col4, col5, col6, col7, col8 = st.columns((1, 2, 2, 2, 2, 2, 2, 2))
    with col1:
        st.write(el.name)
    with col2:
        st.write(el.description)
    with col3:
        st.write(el.role)
    with col4:
        st.write(str(el.instructions)[:100] + "...")
    with col5:
        st.write(el.vibe)
    with col6:
        st.write(el.pic)
    with col7:
        st.write(el.model)
    with col8:
        cols = st.columns([5, 5])

        if cols[0].button("Chat", key="chat_"+str(el.id), use_container_width=True):
            if not st.session_state.runtime_user_id:
                st.warning('Bạn cần chọn user', icon="⚠️")
            else:
                if el.type == "chart_agent":
                    st.session_state['chat_agent'] = el.id
                    st.switch_page("pages/chat_chart.py")
                else:
                    st.session_state['chat_agent'] = el.id
                    st.switch_page("pages/chat.py")
        if cols[1].button("Edit", key="edit_agent_"+str(el.id), use_container_width=True):    
            st.session_state.agent_editing = el.id
            st.switch_page("pages/update_agent.py")


