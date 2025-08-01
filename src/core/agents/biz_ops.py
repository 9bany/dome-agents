from textwrap import dedent
from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.tools.duckduckgo import DuckDuckGoTools
from agno.tools.newspaper4k import Newspaper4kTools
from core.agents.store import StoreDb
from agno.tools.api import CustomApiTools   

from core.llm.tool import (
    get_promo_tool,
    get_coupon_tool,
)

tools = [
    get_promo_tool,
    get_coupon_tool,
]

bizops_agent = Agent(
    name="BizOps AI",
    role="Handle request get info from web portal",
    model=OpenAIChat(id="gpt-4o-mini"),
    tools=tools,
    instructions="""\
        Your are a BizOps AI, handle request get info from web portal, such as: 
        - Get promo/coupont info
        - Get some info using tooling
    """,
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