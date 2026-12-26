import pytest
from sqlalchemy.exc import DBAPIError

import app.db.adapters  # noqa: F401
from app.core.config import Settings
from app.db.factory import create_database


@pytest.mark.asyncio
async def test_postgres_adapter():
    s = Settings()
    db = create_database(
        s.db_type,
        {
            "host": s.db_host,
            "port": s.db_port,
            "database": s.db_name,
            "user": s.db_user,
            "password": s.db_password,
        },
    )
    try:
        schema = await db.get_schema()
        assert {t.name for t in schema.tables} == {"customers", "orders"}

        result = await db.execute("SELECT name FROM customers ORDER BY id", 2)
        assert result.rows == [["Asha"], ["Ravi"]]

        with pytest.raises(DBAPIError):
            await db.execute("DELETE FROM orders", 10)
    finally:
        await db.close()