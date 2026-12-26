from typing import Any

from pydantic import BaseModel


class Column(BaseModel):
    name: str
    type: str


class Table(BaseModel):
    name: str
    columns: list[Column]


class Schema(BaseModel):
    tables: list[Table]


class QueryResult(BaseModel):
    columns: list[str]
    rows: list[list[Any]]