from typing import Optional
from sqlmodel import Field, SQLModel


class Driver(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    driver_ref: str = Field(index=True, unique=True)
    name: str
    code: Optional[str] = None
    last_name: str
    nationality: str
    number: Optional[int] = None
