from agno.agent.agent import Agent
from agno.memory.v2.db.sqlite import SqliteMemoryDb
from agno.memory.v2.db.postgres import PostgresMemoryDb
from agno.memory.v2.memory import Memory
from agno.storage.postgres import PostgresStorage
from agno.models.openai import OpenAIChat
from core.config import Config

class SingletonMem(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            instance = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance
        return cls._instances[cls]
    
class StoreDb(metaclass=SingletonMem):

    def __init__(self) -> None:

        memory_db = PostgresMemoryDb(schema="public", 
                                     table_name="tb_memory", 
                                     db_url=Config().pg_config.pg_uri)
        data_agent_store = PostgresStorage(schema="public", 
                                        table_name="tb_data_agent_sessions", 
                                        db_url=Config().pg_config.pg_uri)

        searcher_agent_store = PostgresStorage(schema="public", 
                                        table_name="tb_searcher_agent_sessions", 
                                        db_url=Config().pg_config.pg_uri)

        self.memory_store = Memory(
            model=OpenAIChat(id="gpt-4.1"),
            db=memory_db)
        self.data_agent_store = data_agent_store 
        self.searcher_agent_store = searcher_agent_store
