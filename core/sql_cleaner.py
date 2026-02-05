# core/sql_cleaner.py

import re


def clean_sql(sql: str) -> str:
    """
    Removes markdown code fences and language tags from LLM-generated SQL.
    """
    sql = re.sub(r"```[a-zA-Z]*", "", sql)
    sql = sql.replace("```", "")
    return sql.strip()