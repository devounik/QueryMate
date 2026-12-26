from typing import Protocol

from app.core.models import Schema


class SQLGenerator(Protocol):
    async def generate(self, question: str, schema: Schema, dialect: str) -> str: ...


class SQLGuard(Protocol):
    def validate(self, sql: str, dialect: str) -> str: ...