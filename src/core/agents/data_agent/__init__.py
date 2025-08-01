from .agent import (
    get_sql_agent, 
    agent_knowledge as data_agent_knowledge
)

reasoning_data_agent = get_sql_agent(
    name="Data Agent", model_id="openai:o4-mini"
)

__all__ = [
    "reasoning_data_agent",
    "data_agent_knowledge",
]
