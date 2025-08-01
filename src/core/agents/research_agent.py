from textwrap import dedent
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.newspaper4k import Newspaper4kTools
from core.agents.store import StoreDb

research_agent = Agent(
    name="Research AI",
    role="Handle web search requests",
    model=OpenAIChat(id="gpt-4o-mini"),
    tools=[DuckDuckGoTools()],
    instructions="Always include sources.",
    reasoning=bool,
    reasoning_max_steps=5,
    reasoning_min_steps=1,
    reasoning_model=OpenAIChat(id="gpt-4.1"),
    enable_agentic_memory=True,
    show_tool_calls=True,
    add_datetime_to_instructions=True,
    memory=StoreDb().memory_store,
    enable_user_memories=True,
    enable_session_summaries=True,
    storage=StoreDb().searcher_agent_store,
    add_history_to_messages=True,
    num_history_responses=100,
    markdown=True,
)