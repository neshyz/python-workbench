from typing import Optional
from sqlmodel import SQLModel, Field, Session, select
from mysql import get_session

class User(SQLModel, table=True):
    id: Optional[int] = Field(primary_key=True)
    name: str = Field()
