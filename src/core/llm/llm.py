from langchain_openai import ChatOpenAI
from core.config import Config
from core.llm.prompt import chat_agent_prompt
from pydantic import BaseModel
from helpers.helpers import md5_string
from datetime import datetime
from typing import Optional
from langgraph.prebuilt import create_react_agent
from typing import Any
from core.llm.tool import (
    get_promo_tool,
    get_coupon_tool,
    get_orders_tool,
    get_order_tool,
    get_tax_refund_tool,
    get_cancel_order_tool,
)

class ChatAgent(BaseModel):
    name: str
    description: Optional[str] = None
    vibe: Optional[str]
    instructions: Optional[str] = None
    role_instructions: str


class ChatHistory(BaseModel):
    role: str
    content: Any
    context: Optional[str] = None
    timestamp: datetime

class ChatUser(BaseModel):
    user_id: int
    user_name: str
    gender: str
    gender: Optional[str] = None
    dob: Optional[str] = None
    tier: int


class SingletonMeta(type):
    _instances = {}

    def __call__(cls, *args, **kwargs):
        ins = md5_string(f"{cls}{args}{kwargs}")
        if ins not in cls._instances:
            print(f"creating {cls.__name__}/{args}/{kwargs}")
            instance = super().__call__(*args, **kwargs)
            cls._instances[ins] = instance
        return cls._instances[ins]


class LLM(metaclass=SingletonMeta):
    def __init__(self, model):
        self.client = ChatOpenAI(
            api_key=Config().openai_config.openai_api_key, model=model, temperature=0.1
        )

    def enrich_context(self, context: str, agent: ChatAgent, user: ChatUser) -> str:
        temp = ""
        more = [
            [agent.instructions, ""],
            [agent.role_instructions, ""],
            [agent.vibe, "Hãy thể hiện phong cách: "],
            [user.user_id, "Mã người (user_id) đang chat với bạn là: "],
            [user.user_name, "Tên của người đang chat với bạn là: "],
            [user.gender, "Giới tính của người đang chat với bạn là: "],
            [user.dob, "Ngày sinh của người đang chat với bạn là: "],
        ]
        for inst in more:
            if inst[0]:
                temp = f"{temp}\n{inst[1]}{inst[0]}\n"
        return f"{context}\nInstructions:\n{temp}"

    def generate_response(
        self,
        user_query: str,
        context: str,
        histories: list[ChatHistory],
        agent: ChatAgent,
        user: ChatUser,
    ) -> str:
        agent_llm = create_react_agent(
            self.client, [],
        )

        messages = [
            {
                "role": "system",
                "content": chat_agent_prompt.format(
                    name=agent.name,
                    description=agent.description or "Không có mô tả",
                ),
            }
        ]

        for history in histories:
            messages.append({"role": history.role, "content": history.content})

        context = self.enrich_context(context, agent, user)
        messages.append(
            {
                "role": "user",
                "content": f"[CONTEXT]\n{context}\n\n[QUESTION]\n{user_query}",
            }
        )

        return agent_llm.invoke(messages)["messages"][-1]["content"]

    def generate_response_stream(
        self,
        user_query: str,
        context: str,
        histories: list[ChatHistory],
        agent: ChatAgent,
        user: ChatUser,
    ):
        agent_llm = create_react_agent(
            self.client,
            [
                get_order_tool,
                get_orders_tool,
                get_tax_refund_tool,
                get_cancel_order_tool,
                get_coupon_tool,
                get_promo_tool,
            ],
        )

        messages = [
            {
                "role": "system",
                "content": chat_agent_prompt.format(
                    name=agent.name,
                    description=agent.description or "Không có mô tả",
                ),
            }
        ]

        for history in histories:
            messages.append({"role": history.role, "content": history.content})

        context = self.enrich_context(context, agent, user)
        messages.append(
            {
                "role": "user",
                "content": f"[CONTEXT]\n{context}\n\n[QUESTION]\n{user_query}",
            }
        )

        print(messages)

        for chunk, metadata in agent_llm.stream(
            {"messages": messages},
            stream_mode="messages",
        ):
            if metadata["langgraph_node"] == "agent":
                yield chunk
