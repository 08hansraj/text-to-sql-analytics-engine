# core/sql_execution.py

from prompts.templates import SQL_FIX_PROMPT
from core.sql_cleaner import clean_sql
from core.sql_safety import is_safe_sql


def execute_with_retry(db, llm, sql_clean: str, max_retries: int = 1):
    for attempt in range(max_retries + 1):
        try:
            if not is_safe_sql(sql_clean):
                raise ValueError("Unsafe SQL detected. Only SELECT queries are allowed.")

            return db.run(sql_clean)

        except Exception as e:
            if attempt == max_retries:
                raise

            fixed = llm.invoke(
                SQL_FIX_PROMPT.format(
                    schema=db.get_table_info(),
                    sql=sql_clean,
                    error=str(e)
                )
            ).content

            sql_clean = clean_sql(fixed)