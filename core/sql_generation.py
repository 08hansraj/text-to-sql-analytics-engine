# core/sql_generation.py


from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


from config import RELATIONSHIPS
from prompts.templates import SQL_PROMPT




def build_sql_generation_chain(db, llm):
"""Creates the LangChain pipeline that generates SQL from a question."""


return (
RunnablePassthrough.assign(
schema=lambda _: db.get_table_info(),
relationships=lambda _: RELATIONSHIPS
)
| SQL_PROMPT
| llm
| StrOutputParser()
)