from typing import Optional
from sqlmodel import Field, SQLModel
from sqlalchemy import Column
from sqlalchemy.types import JSON


class Drivers(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    driver_ref: str = Field(index=True, unique=True)
    name: str
    code: Optional[str] = None
    last_name: str
    nationality: str
    number: Optional[int] = None


class Circuits(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    circuit_ref: str = Field(index=True, unique=True)
    url: str
    name: str
    locality: str
    country: str


class Constructors(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    constructor_ref: str = Field(index=True, unique=True)
    name: str
    nationality: str
    url: str


class Races(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    season: int
    round: int
    name: str
    circuit_id: int = Field(foreign_key="circuits.id")
