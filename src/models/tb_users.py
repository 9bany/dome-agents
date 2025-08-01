from typing import ClassVar
from typing import Optional
from sqlalchemy.dialects.postgresql import JSONB

from sqlmodel import Field, SQLModel


class TbUsers(SQLModel, table=True):
    __tablename__ = "tb_users"
    unique_keys: ClassVar[set[str]] = {"user_id"}
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: int = Field(unique=True)
    user_name: str
    gender: str
    gender: Optional[str] = None
    dob: Optional[str] = None
    tax_refund: Optional[dict] = Field(sa_type=JSONB, nullable=True)
    tier: int
