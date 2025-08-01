from enum import Enum


class AgentRole(str, Enum):
    CS = "CS"
    HR = "HR"
    Reporter = "Reporter"
    BizOps = "BizOps"


class MessageRole(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"
