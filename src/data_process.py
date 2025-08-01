import os
from os.path import join, dirname
from core.config import Config

dotenv_path = join(dirname(dirname(__file__)), ".env")
os.environ["PROJECT_DIR"] = dirname(dirname(__file__))
Config(env_file=dotenv_path, data_injection={"any": "yes"})

from core.processors.data_agent import load_knowledge
from core.processors.load_f1_data import load_f1_data


def fake_data():
    import urllib3

    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    load_f1_data()


if __name__ == "__main__":
    load_knowledge()
    fake_data()