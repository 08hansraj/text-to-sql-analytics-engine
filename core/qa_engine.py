# core/qa_engine.py

from prompts.templates import ANSWER_PROMPT
from core.sql_cleaner import clean_sql
from core.sql_execution import execute_with_retry
from core.sql_generation import build_sql_generation_chain


def answer_question(question: str, db, llm):
    sql_chain = build_sql_generation_chain(db, llm)

    sql = sql_chain.invoke({"question": question})
    sql_clean = clean_sql(sql)

    result = execute_with_retry(db, llm, sql_clean)

    answer = llm.invoke(
        ANSWER_PROMPT.format(
            question=question,
            sql=sql_clean,
            result=result
        )
    ).content

    return answer, sql_clean