import re

CODE_BLOCK = re.compile(r"```(?:\w+)?\s*(.*?)```", re.DOTALL)


def clean_sql(reply: str) -> str:
    """Return the SQL from a model reply, without Markdown code fences."""
    match = CODE_BLOCK.search(reply)
    sql = match.group(1) if match else reply
    return sql.strip()