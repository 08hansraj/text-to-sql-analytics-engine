# prompts/templates.py

from langchain_core.prompts import PromptTemplate

SQL_PROMPT = PromptTemplate.from_template(
    """
You are a senior data engineer writing MySQL queries.

DATABASE SCHEMA:
{schema}

DATABASE RELATIONSHIPS:
{relationships}

RULES:
- Use JOINs based on the relationships above
- If a question references an entity by index or ID, join the dimension table
- Prefer human-readable attributes (names) over numeric IDs
- Generate ONLY SELECT queries
- Output ONLY SQL

QUESTION:
{question}
"""
)

SQL_FIX_PROMPT = PromptTemplate.from_template(
    """
The following SQL query failed to execute.

DATABASE SCHEMA:
{schema}

ORIGINAL SQL:
{sql}

ERROR MESSAGE:
{error}

TASK:
Fix the SQL so it runs correctly.
Return ONLY the corrected SQL.
"""
)

ANSWER_PROMPT = PromptTemplate.from_template(
    """
You are a data analyst.

Given:
- The user's question
- The SQL query that was executed
- The SQL query result

Write a clear, concise natural language answer.
If the result is empty, say that no data was found.

Question:
{question}

SQL Query:
{sql}

SQL Result:
{result}
"""
)