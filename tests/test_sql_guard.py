import pytest

from app.guard.sql_guard import SqlglotGuard, UnsafeQueryError

guard = SqlglotGuard()


@pytest.mark.parametrize("sql", [
    "SELECT * FROM customers",
    "SELECT name FROM customers;",
    "WITH t AS (SELECT id FROM orders) SELECT count(*) FROM t",
    "SELECT * FROM orders WHERE note = 'drop table'",
])
def test_allows_select(sql):
    assert guard.validate(sql, "postgres")


@pytest.mark.parametrize("sql", [
    "",
    "not sql at all (",
    "DELETE FROM customers",
    "UPDATE customers SET name = 'x'",
    "DROP TABLE customers",
    "TRUNCATE customers",
    "SELECT 1; DROP TABLE customers",
    "WITH d AS (DELETE FROM orders RETURNING *) SELECT * FROM d",
    "SELECT * INTO backup FROM customers",
    "SELECT * FROM customers FOR UPDATE",
    "SELECT pg_sleep(10)",
    "SELECT set_config('statement_timeout', '0', false)",
    "SELECT * FROM pg_catalog.pg_user",
    "SELECT * FROM information_schema.tables",
])
def test_rejects_unsafe(sql):
    with pytest.raises(UnsafeQueryError):
        guard.validate(sql, "postgres")