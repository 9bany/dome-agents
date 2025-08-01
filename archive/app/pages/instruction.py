import streamlit as st

from request import get_instructions

st.set_page_config(layout="wide")

from libs.float import *

float_init(theme=False)

col1 = st.columns(1)
if col1[0].button("Trở về trang home"):
    st.session_state.chat_agent = None
    st.session_state.runtime_user_id = None
    st.switch_page("agents.py")
col1[0].float("left: 10%")

st.title("Danh sách instruction")
st.write("Tạo instruction mới?")
if st.button("Create"):
    st.switch_page("pages/create_instruction.py")

# Initialization
if 'editing_instruction' not in st.session_state:
    st.session_state['editing_instruction'] = ''

instructions = get_instructions()

colms = st.columns((1, 2, 2, 1))
fields = ["Id", 'Role', 'Instructions', 'Action']
for col, field_name in zip(colms, fields):
    # header
    col.write(f"##### {field_name}")

for index, el in enumerate(instructions):
    st.markdown("""---""")
    col1, col2, col3, col4 = st.columns((1, 2, 2, 1))
    with col1:
        st.write(el.id)
    with col2:
        st.write(el.role)
    with col3:
        st.write(el.instructions)
    with col4:
        if st.button("Chỉnh sửa", key="Chỉnh sửa" + str(el.id)):
            st.session_state['editing_instruction'] = el.id
            st.switch_page("pages/update_instruction.py")
