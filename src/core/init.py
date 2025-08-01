from sqlalchemy import create_engine

from core.config import Config
from helpers.dml_helper import DmlHelper
from helpers.helpers import *
from helpers.logger import get_logger

logger = get_logger(__file__)


def init_database():
    from sqlmodel import SQLModel
    from models.tb_users import TbUsers

    engine_postgres = create_engine(Config().pg_config.pg_uri)
    fake_data = file_get_json(f"{Config().src_dir}/data/fake1.json")

    SQLModel.metadata.create_all(engine_postgres)
    for user in fake_data["users"]:
        DmlHelper.upsert(engine_postgres, TbUsers(**user))
    logger.info("Database initialized")
