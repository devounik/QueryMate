from abc import ABC, abstractmethod
from typing import ClassVar

from pydantic import BaseModel

from app.core.models import QueryResult, Schema


class DatabaseAdapter(ABC):
    dialect: ClassVar[str]
    config_model: ClassVar[type[BaseModel]]

    def __init__(self, config: BaseModel):
        self.config = config

    @abstractmethod
    async def get_schema(self) -> Schema: ...

    @abstractmethod
    async def execute(self, sql: str, max_rows: int) -> QueryResult: ...

    @abstractmethod
    async def close(self) -> None: ...