from typing import List, Optional

import requests
from pydantic import BaseModel

BASE_URL = "http://localhost:8080"


class Agent(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    role: Optional[str] = None
    instructions: Optional[str] = None
    vibe: Optional[str] = None
    model: Optional[str] = None
    pic: Optional[str] = None
    type: Optional[str] = None


class Knowledge(BaseModel):
    id: int
    name: str
    role: str
    text: Optional[str] = None


class GlobalInstruction(BaseModel):
    id: int
    role: str
    instructions: Optional[str] = None


class User(BaseModel):
    user_id: int
    user_name: str


class ChatMessage(BaseModel):
    role: str
    content: str


class Tool(BaseModel):
    id: int
    name: str
    description: Optional[str] = None


def send_message(agent, message):
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"agent": agent, "message": message},
        stream=True
    )
    return response


def upload_pdfs(files):
    res = []
    for file in files:
        files_data = {'file': (file.name, file, 'application/pdf')}
        r = requests.post(f"{BASE_URL}/upload", files=files_data)
        res.append(r.json())
    return res


def fetch_tools():
    res = requests.get(f"{BASE_URL}/tools")
    res.raise_for_status()
    agents_raw = res.json()
    return [Tool(**agent) for agent in agents_raw]

def create_session(user_id: int, title: str):
    res = requests.post(f"{BASE_URL}/session", json={
        "title": title,
        "user_id": user_id,
    })
    res.raise_for_status()
    return res.json()

def get_sessions(user_id: int):
    res = requests.get(f"{BASE_URL}/session/{user_id}")
    res.raise_for_status()
    return res.json()

def chat_with_agent(agent_id: int, user_id: int, session_id: int, message: str):
    payload = {
        "agent_id": agent_id,
        "user_id": user_id,
        "message": message,
        "session_id": session_id,
    }

    try:
        with requests.post(f"{BASE_URL}/chat", json=payload, stream=True) as response:
            response.raise_for_status()
            for chunk in response.iter_content(chunk_size=512):
                if chunk:
                    yield chunk.decode("utf-8")
    except Exception as e:
        yield f"[Lỗi]: {e}"

def chat_with_agent_v2(agent_id: int, user_id: int, messages: list[dict], images: list[str], user_input: str):
    payload = {
        "agent_id": agent_id,
        "user_id": user_id,
        "messages": messages,
        "images": images, 
        "user_input": user_input,
    }

    try:
        with requests.post(f"{BASE_URL}/chat/image", json=payload, stream=True) as response:
            response.raise_for_status()
            for chunk in response.iter_content(chunk_size=512):
                if chunk:
                    yield chunk.decode("utf-8")
    except Exception as e:
        yield f"[Lỗi]: {e}"


def create_agent(data):
    r = requests.post(f"{BASE_URL}/agents", json=data)
    return r.json()


def get_agents() -> list[Agent]:
    res = requests.get(f"{BASE_URL}/agents")
    res.raise_for_status()
    agents_raw = res.json()
    return [Agent(**agent) for agent in agents_raw]


def get_agent(agent_id) -> Agent:
    res = requests.get(f"{BASE_URL}/agents/{agent_id}")
    res.raise_for_status()
    return Agent(**res.json())


def update_agent(agent_id, data):
    res = requests.put(f"{BASE_URL}/agents/{agent_id}", json=data)
    res.raise_for_status()
    return res.json()


def delete_agent(agent_id):
    res = requests.delete(f"{BASE_URL}/agents/{agent_id}")
    res.raise_for_status()
    return res.json()


def suggest_agent(data) -> Agent:
    class _Tmp(BaseModel):
        name: str
        description: str
        role: str

    res = requests.post(f"{BASE_URL}/agents/suggest", json=data)
    res.raise_for_status()
    new = _Tmp(**res.json())

    return Agent(id=0, name=new.name, description=new.description, role=new.role)


def get_knowledges() -> list[Knowledge]:
    res = requests.get(f"{BASE_URL}/knowledges")
    res.raise_for_status()
    lsit_raw = res.json()
    return [Knowledge(**knowledge) for knowledge in lsit_raw]


def get_knowledge_by_name(name: str) -> list[Knowledge]:
    res = requests.get(f"{BASE_URL}/knowledges/{name}")
    res.raise_for_status()
    return Knowledge(**res.json())


def update_knowledge(name, data):
    res = requests.put(f"{BASE_URL}/knowledges/{name}", json=data)
    res.raise_for_status()
    return res.json()


def create_knowledge(data):
    res = requests.post(f"{BASE_URL}/knowledges", json=data)
    res.raise_for_status()
    return res.json()


def get_instruction_by_id(id) -> GlobalInstruction:
    res = requests.get(f"{BASE_URL}/instructions/{id}")
    res.raise_for_status()
    return GlobalInstruction(**res.json())


def get_instructions() -> list[GlobalInstruction]:
    res = requests.get(f"{BASE_URL}/instructions")
    res.raise_for_status()
    lsit_raw = res.json()
    return [GlobalInstruction(**knowledge) for knowledge in lsit_raw]


def update_instruction(id, data):
    res = requests.put(f"{BASE_URL}/instructions/{id}", json=data)
    res.raise_for_status()
    return res.json()


def create_instruction(data):
    res = requests.post(f"{BASE_URL}/instructions", json=data)
    res.raise_for_status()
    return res.json()


def get_roles() -> List[str]:
    res = requests.get(f"{BASE_URL}/roles")
    res.raise_for_status()
    lsit_raw = res.json()
    return [el for el in lsit_raw]


def get_users() -> List[User]:
    res = requests.get(f"{BASE_URL}/users")
    res.raise_for_status()
    lsit_raw = res.json()
    return [User(**user) for user in lsit_raw]


def get_chat_history(user_id, agent_id, session_id) -> List[ChatMessage]:
    res = requests.get(f"{BASE_URL}/chat/history?user_id={user_id}&agent_id={agent_id}&session_id={session_id}")
    res.raise_for_status()
    lsit_raw = res.json()
    return [ChatMessage(**m) for m in lsit_raw]
