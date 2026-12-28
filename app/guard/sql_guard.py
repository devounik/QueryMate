import sqlglot
from sqlglot import exp
from sqlglot.errors import SqlglotError


class UnsafeQueryError(ValueError):
    """Raised when SQL is not a single read-only SELECT."""


FORBIDDEN_NODES = (
    exp.Insert, exp.Update, exp.Delete, exp.Merge,
    exp.Create, exp.Drop, exp.Alter, exp.TruncateTable,
    exp.Into, exp.Lock, exp.Command,
)
BLOCKED_PREFIXES = ("pg_", "lo_", "dblink")
BLOCKED_FUNCTIONS = {"set_config", "query_to_xml", "nextval", "setval"}


class SqlglotGuard:
    def __init__(self, dialect: str = "postgres") -> None:
        self.dialect = dialect

    def validate(self, sql: str) -> str:
        try:
            statements = [s for s in sqlglot.parse(sql, read=self.dialect) if s]
        except SqlglotError as error:
            raise UnsafeQueryError("Could not parse SQL") from error

        if len(statements) != 1:
            raise UnsafeQueryError("Exactly one statement is allowed")
        tree = statements[0]
        if not isinstance(tree, exp.Select):
            raise UnsafeQueryError("Only SELECT is allowed")

        for node in tree.walk():
            if isinstance(node, FORBIDDEN_NODES):
                raise UnsafeQueryError(f"Forbidden operation: {node.key}")
            if isinstance(node, exp.Anonymous):
                name = node.name.lower()
                if name in BLOCKED_FUNCTIONS or name.startswith(BLOCKED_PREFIXES):
                    raise UnsafeQueryError(f"Forbidden function: {name}")
            if isinstance(node, exp.Table) and (
                node.name.lower().startswith("pg_")
                or node.db.lower() in ("pg_catalog", "information_schema")
            ):
                raise UnsafeQueryError("System tables are not allowed")

        return tree.sql(dialect=self.dialect)