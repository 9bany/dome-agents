from core.agents import data_agent_knowledge
from agno.utils.log import logger

def load_knowledge(recreate: bool = True):
    logger.info("Loading SQL agent knowledge.")
    data_agent_knowledge.load(recreate=recreate)
    logger.info("SQL agent knowledge loaded.")
