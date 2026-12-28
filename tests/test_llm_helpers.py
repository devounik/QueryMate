from app.core.models import Column, Schema, Table
from app.llm.cleaning import clean_sql
from app.llm.prompts import build_prompt


def test_prompt_includes_schema_and_question():
    schema = Schema(tables=[Table(name="users", columns=[Column(name="id", type="int")])])
    prompt = build_prompt("How many users?", schema, "postgres")
    assert "users(id int)" in prompt
    assert "How many users?" in prompt


def test_clean_sql_removes_fences():
    assert clean_sql("Here:\n```sql\nSELECT 1\n```") == "SELECT 1"


def test_clean_sql_keeps_plain_sql():
    assert clean_sql("  SELECT 1\n") == "SELECT 1"