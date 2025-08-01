import os
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from openai import AsyncOpenAI
from core.db import init_db
from os.path import join, dirname
from core.config import Config
from fastapi.staticfiles import StaticFiles

dotenv_path = join(dirname(dirname(__file__)), ".env")
os.environ["PROJECT_DIR"] = dirname(dirname(__file__))
Config(env_file=dotenv_path, data_injection={"any": "yes"})

from core.agents import research_agent, reasoning_data_agent
from core.services import Services, serve_playground_app

app = FastAPI()
agents = [
    research_agent,
    reasoning_data_agent,   
]

workflows = []

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = AsyncOpenAI(api_key=Config().openai_config.openai_api_key)

init_db()

app = Services(api_app=app, workflows=workflows).get_app()

app.mount("/images", StaticFiles(directory="src/static/images"), name="images")

if __name__ == "__main__":
    serve_playground_app("main:app", reload=True)