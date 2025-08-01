import datetime
import os

from dotenv import load_dotenv
from config.app_config import AppConfig
from config.db import PostgresConfig
from config.openai_config import OpenAIConfig
from config.qdrant_config import QdrantConfig
from config.ops_config import BizOpsConfig

class Singleton(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            cls._instances[cls] = super(
                Singleton, cls).__call__(*args, **kwargs)
        return cls._instances[cls]


class Config(metaclass=Singleton):

    def __init__(self, env_file=None, data_injection=None) -> None:
        init_message = "Initialize Config only once"

        if env_file is not None:
            load_dotenv(env_file)
            init_message += f", env file {env_file}"

        data_config = os.environ.copy()

        if data_injection is not None:
            data_config.update(data_injection)
            init_message += ", data injection length: {}".format(len(data_injection))

        print("{}, at {}".format(init_message, datetime.datetime.now()))

        self.all_config = data_config
        self.app_config = AppConfig(data_config)
        self.openai_config = OpenAIConfig(data_config)
        self.pg_config = PostgresConfig(data_config)
        self.qdrant_config = QdrantConfig(data_config)
        self.project_dir = data_config.get("PROJECT_DIR")
        self.src_dir = os.path.join(self.project_dir, 'src')
        self.biz_ops = BizOpsConfig(data_config)
        self.data_src = PostgresConfig(data_config)
