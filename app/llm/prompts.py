from app.core.models import Schema


def build_prompt(question: str, schema: Schema, dialect: str) -> str:
    tables = "\n".join(
        f"{table.name}({', '.join(f'{c.name} {c.type}' for c in table.columns)})"
        for table in schema.tables
    )
    return (
        f"You write {dialect} SQL.\n"
        "Return exactly one read-only SELECT statement and nothing else.\n"
        "Use only the tables and columns listed below.\n\n"
        f"Schema:\n{tables}\n\n"
        f"Question: {question}\nSQL:"
    )