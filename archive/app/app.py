import streamlit as st

pages = {
    "Agents": [
        st.Page("agents.py", title="agents"),
        st.Page("pages/update_agent.py", title="update agent"),
        st.Page("pages/create_agent.py", title="create agent"),
    ],
    "Chat": [
        st.Page("pages/chat.py", title="chat"),
        st.Page("pages/chat_chart.py", title="chat_chart"),
    ],
    "Other": [
        st.Page("pages/knowledge.py", title="knowledge"),
        st.Page("pages/create_knowledge.py", title="create knowledge"),
        st.Page("pages/update_knowledge.py", title="update knowledge"),

        st.Page("pages/instruction.py", title="global instruction"),
        st.Page("pages/create_instruction.py", title="create global instruction"),
        st.Page("pages/update_instruction.py", title="update global instruction"),
    ],
}

# sidebar
pg = st.navigation(pages, position="hidden", expanded=False)
pg.run()

