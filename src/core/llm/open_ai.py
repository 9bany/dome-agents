import openai
import json
from openai import AsyncOpenAI, OpenAI
from core.config import Config
from pydantic import BaseModel
from typing import Optional, List

class Agent(BaseModel):
    name: str
    description: Optional[str] = None
    role: Optional[str] = None
    responsibility: List[str]

def suggest_agent_info(name: str, desc: str) -> Optional[Agent]: 
    client = OpenAI(api_key=Config().openai_config.openai_api_key)

    info = f"Tôi có một agent tên là \"{name}\""
    if desc != "":
        info += f"mô tả là \"{desc}r\"" 

    prompt = info + """.

    Hãy hoàn thiện các thông tin sau và trả về đúng định dạng JSON hợp lệ (không dùng markdown, không giải thích gì thêm, thông tin bằng tiếng việt):

    {
    "name": string,
    "description": string,
    "role": string,
    "responsibility": string[]
    }"""

    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        temperature=1
    )

    content = response.choices[0].message.content

    try:
        data = json.loads(content)
        return Agent(**data)
    except json.JSONDecodeError as e:
        print("ERROR:", e)
        return None


