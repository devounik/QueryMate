from pydantic import BaseModel, SecretStr
from sqlalchemy import URL, text
from sqlalchemy.ext.asyncio import create_async_engine

from app.core.models import Column, QueryResult, Schema, Table
from app.db.base import DatabaseAdapter
from app.db.factory import register


class PostgresConfig(BaseModel):
    host: str
    port: int = 5432
    database: str
    user: str
    password: SecretStr


@register("postgres")
class PostgresAdapter(DatabaseAdapter):
    dialect = "postgres"
    config_model = PostgresConfig

    def __init__(self, config: PostgresConfig):
        super().__init__(config)
        url = URL.create(
            "postgresql+asyncpg",
            username=config.user,
            password=config.password.get_secret_value(),
            host=config.host,
            port=config.port,
            database=config.database,
        )
        self.engine = create_async_engine(
            url,
            connect_args={
                "server_settings": {
                    "default_transaction_read_only": "on",
                    "statement_timeout": "5000",
                }
            },
        )

    async def get_schema(self) -> Schema:
        query = text(
            "SELECT table_name, column_name, data_type "
            "FROM information_schema.columns "
            "WHERE table_schema = 'public' "
            "ORDER BY table_name, ordinal_position"
        )
        async with self.engine.connect() as conn:
            rows = (await conn.execute(query)).all()

        tables: dict[str, list[Column]] = {}
        for table, column, data_type in rows:
            tables.setdefault(table, []).append(Column(name=column, type=data_type))
        return Schema(tables=[Table(name=n, columns=c) for n, c in tables.items()])

    async def execute(self, sql: str, max_rows: int) -> QueryResult:
        async with self.engine.connect() as conn:
            result = await conn.exec_driver_sql(sql)
            return QueryResult(
                columns=list(result.keys()),
                rows=[list(row) for row in result.fetchmany(max_rows)],
            )

    async def close(self) -> None:
        await self.engine.dispose()