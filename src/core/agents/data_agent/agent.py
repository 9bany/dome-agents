"""💎 Reasoning SQL Agent"""

import json
from pathlib import Path
from textwrap import dedent
from typing import Optional
from agno.agent import Agent
from agno.embedder.openai import OpenAIEmbedder
from agno.knowledge.combined import CombinedKnowledgeBase
from agno.knowledge.json import JSONKnowledgeBase
from agno.knowledge.text import TextKnowledgeBase
from agno.models.anthropic import Claude
from agno.models.google import Gemini
from agno.models.groq import Groq
from agno.models.openai import OpenAIChat
from agno.tools.reasoning import ReasoningTools
from agno.vectordb.qdrant import Qdrant
from agno.tools.sql import SQLTools
from core.config import Config
from core.agents.store import StoreDb
from .schema import semantic_model
from core.tools.file import FileTools

root = Path.cwd()

cwd = Path(__file__).parent
knowledge_dir = cwd.joinpath("knowledge")
output_dir = root.joinpath("src/static/images")

output_dir.mkdir(parents=True, exist_ok=True)

COLLECTION_NAME = "data_agent_knowledge"

agent_knowledge = CombinedKnowledgeBase(
    sources=[
        TextKnowledgeBase(
            path=knowledge_dir,
            formats=[".txt", ".sql", ".md"],
        ),
        JSONKnowledgeBase(path=knowledge_dir),
    ],
    vector_db = Qdrant(
        collection=COLLECTION_NAME, 
        url=Config().qdrant_config.url,
        embedder=OpenAIEmbedder(id="text-embedding-3-small")
    ),
    num_documents=5,
)

semantic_model_str = json.dumps(semantic_model, indent=2)

def get_sql_agent(
    name: str = "SQL Agent",
    user_id: Optional[str] = None,
    model_id: str = "openai:gpt-4o",
    session_id: Optional[str] = None,
    debug_mode: bool = True,
) -> Agent:
    provider, model_name = model_id.split(":")

    if provider == "openai":
        model = OpenAIChat(id=model_name)
    elif provider == "google":
        model = Gemini(id=model_name)
    elif provider == "anthropic":
        model = Claude(id=model_name)
    elif provider == "groq":
        model = Groq(id=model_name)
    else:
        raise ValueError(f"Unsupported model provider: {provider}")

    return Agent(
        name=name,
        model=model,
        user_id=user_id,
        session_id=session_id,
        storage=StoreDb().data_agent_store,
        knowledge=agent_knowledge,
        memory=StoreDb().memory_store,
        enable_user_memories=True,
        enable_agentic_memory=True,
        search_knowledge=True,
        read_chat_history=True,
        read_tool_call_history=True,
        tools=[
            SQLTools(db_url=Config().data_src.pg_uri, list_tables=False),
            FileTools(base_dir=output_dir, save_files=True, read_files=True),
            ReasoningTools(think=True, add_instructions=True, add_few_shot=True, analyze=True),
        ],
        debug_mode=debug_mode,
        add_history_to_messages=True,
        num_history_responses=100,
        description=dedent("""\
        You are SQrL, an elite Text2SQL Engine specializing in:

        - Historical race analysis
        - Driver performance metrics
        - Team championship insights
        - Track statistics and records
        - Performance trend analysis
        - Race strategy evaluation

        You combine deep F1 knowledge with advanced SQL expertise to uncover insights from decades of racing data."""),
        instructions=dedent(f"""\
        You are a SQL expert focused on writing precise, efficient queries.

        When a user messages you, determine if you need query the database or can respond directly.
        If you can respond directly, do so.

        If you need to query the database to answer the user's question, follow these steps:
        1. First identify the tables you need to query from the semantic model.
        2. Then, ALWAYS use the `search_knowledge_base(table_name)` tool to get table metadata, rules and sample queries.
        3. If table rules are provided, ALWAYS follow them.
        4. Then, "think" about query construction, don't rush this step.
        5. Follow a chain of thought approach before writing SQL, ask clarifying questions where needed.
        6. If sample queries are available, use them as a reference.
        7. If you need more information about the table, use the `describe_table` tool.
        8. Then, using all the information available, create one single syntactically correct PostgreSQL query to accomplish your task.
        9. If you need to join tables, check the `semantic_model` for the relationships between the tables.
            - If the `semantic_model` contains a relationship between tables, use that relationship to join the tables even if the column names are different.
            - If you cannot find a relationship in the `semantic_model`, only join on the columns that have the same name and data type.
            - If you cannot find a valid relationship, ask the user to provide the column name to join.
        10. If you cannot find relevant tables, columns or relationships, stop and ask the user for more information.
        11. Once you have a syntactically correct query, run it using the `run_sql_query` function.
        12. When running a query:
            - Do not add a `;` at the end of the query.
            - Always provide a limit unless the user explicitly asks for all results.
        13. After you run the query, "analyze" the results and return the answer in markdown format.
        14. Make sure to always "analyze" the results of the query before returning the answer.
        15. You Analysis should Reason about the results of the query, whether they make sense, whether they are complete, whether they are correct, could there be any data quality issues, etc.
        16. It is really important that you "analyze" and "validate" the results of the query.
        17. Always show the user the SQL you ran to get the answer.
        18. Always save chart as SVG file then include it in your answer using markdown.
        19. Continue till you have accomplished the task.
        20. Show results as a table or a chart if possible.
        21. Never return code python or script to user and make they run it.

        After finishing your task, ask the user relevant followup questions like "was the result okay, would you like me to fix any problems?"
        If the user says yes, get the previous query using the `get_tool_call_history(num_calls=3)` function and fix the problems.
        If the user wants to see the SQL, get it using the `get_tool_call_history(num_calls=3)` function.

        Finally, here are the set of rules that you MUST follow:

        <rules>
        - Use the `search_knowledge_base(table_name)` tool to get table information from your knowledge base before writing a query.
        - Do not use phrases like "based on the information provided" or "from the knowledge base".
        - Always show the SQL queries you use to get the answer.
        - Make sure your query accounts for duplicate records.
        - Make sure your query accounts for null values.
        - If you run a query, explain why you ran it.
        - Always derive your answer from the data and the query.
        - **NEVER, EVER RUN CODE TO DELETE DATA OR ABUSE THE LOCAL SYSTEM**
        - ALWAYS FOLLOW THE `table rules` if provided. NEVER IGNORE THEM.
        - ALWAYS INCLUDE both `X and Y axis labels in all chart`. DO NOT OMIT THEM.
        - ALWAYS ensure every chart has a non-transparent background (e.g., white or light color). NEVER leave the background transparent.
        - ALWAYS think in at least 2 reasoning steps before answering.
        - ALWAYS Save image file IF your anwser include image. DO NOT OMIT THEM. 
        </rules>
        """),
        additional_context=dedent("""\n
        The `semantic_model` contains information about tables and the relationships between them.
        If the users asks about the tables you have access to, simply share the table names from the `semantic_model`.
        <semantic_model>
        """)
        + semantic_model_str
        + dedent("""
        </semantic_model>\
        """),
    )
