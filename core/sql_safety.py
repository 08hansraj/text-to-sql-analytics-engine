# core/sql_safety.py

from config import FORBIDDEN_SQL


def is_safe_sql(query: str) -> bool:
    query_upper = query.upper()
    return not any(word in query_upper for word in FORBIDDEN_SQL)