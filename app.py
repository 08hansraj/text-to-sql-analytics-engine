# !pip install langchain
# !pip install langchain-core
# !pip install langchain-community
# !pip install langchain-google-genai
# %pip install -U langchain
# pip install pymysql
# %pip install google-generativeai

from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from langchain_community.utilities import SQLDatabase
from langchain_google_genai import ChatGoogleGenerativeAI

import google.generativeai as genai

# for m in genai.list_models():
#     print(m.name, m.supported_generation_methods)

from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="models/gemini-flash-latest",
    temperature=0
)

# print(llm.invoke("Say hello in one sentence"))


from langchain_community.utilities import SQLDatabase

db = SQLDatabase.from_uri(
    "mysql+pymysql://root:12345@localhost:3306/text_to_sql"
)

RELATIONSHIPS = """
Logical Relationships:
- sales_orders.customer_name_index joins customers.`Customer Index`
- sales_orders.product_description_index joins products.`Index`
- sales_orders.delivery_region_index joins regions.id
- regions.state_code joins state_regions.`State Code`
- products.`Product Name` joins budgets.product_name
"""

sql_prompt = PromptTemplate.from_template(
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

from langchain_core.prompts import PromptTemplate

sql_fix_prompt = PromptTemplate.from_template(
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

from langchain_core.prompts import PromptTemplate

answer_prompt = PromptTemplate.from_template(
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


from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

sql_generation_chain = (
    RunnablePassthrough.assign(
        schema=lambda _: db.get_table_info(),
        relationships=lambda _: RELATIONSHIPS
    )
    | sql_prompt
    | llm
    | StrOutputParser()
)

FORBIDDEN_SQL = [
    "DROP", "DELETE", "UPDATE", "INSERT",
    "ALTER", "TRUNCATE", "CREATE", "REPLACE"
]

def is_safe_sql(query: str) -> bool:
    query_upper = query.upper()
    return not any(word in query_upper for word in FORBIDDEN_SQL)


# def execute_safe_sql(query: str):
#     if not is_safe_sql(query):
#         raise ValueError("Unsafe SQL detected. Only SELECT queries are allowed.")
#     return db.run(query)

import re

def clean_sql(sql: str) -> str:
    """
    Removes markdown code fences and language tags from LLM-generated SQL.
    """
    # Remove ```sql / ```mysql / ``` blocks
    sql = re.sub(r"```[a-zA-Z]*", "", sql)
    sql = sql.replace("```", "")
    return sql.strip()

# def execute_safe_sql(query: str):
#     query = clean_sql(query)

#     if not is_safe_sql(query):
#         raise ValueError("Unsafe SQL detected. Only SELECT queries are allowed.")

#     return db.run(query)


# NEWER WAY TO WRITE THE QUESTION AND DIRECTLY GET THE ANSWER
def execute_with_retry(sql_clean: str, max_retries=1):
    for attempt in range(max_retries + 1):
        try:
            if not is_safe_sql(sql_clean):
                raise ValueError("Unsafe SQL detected.")

            return db.run(sql_clean)

        except Exception as e:
            if attempt == max_retries:
                raise

            sql_clean = clean_sql(
                llm.invoke(
                    sql_fix_prompt.format(
                        schema=db.get_table_info(),
                        sql=sql_clean,
                        error=str(e)
                    )
                ).content
            )


def answer_with_retry(question: str):
    sql = sql_generation_chain.invoke({"question": question})
    sql_clean = clean_sql(sql)

    result = execute_with_retry(sql_clean)


    answer = llm.invoke(
        answer_prompt.format(
            question=question,
            sql=sql_clean,
            result=result
        )
    ).content

    return answer, sql_clean



import streamlit as st

@st.cache_data(show_spinner=False)
def cached_answer(question: str):
    return answer_with_retry(question)

st.set_page_config(
    page_title="Text-to-SQL Analytics Engine",
    layout="centered"
)

st.title("Text-to-SQL Analytics Engine")
st.caption("Ask questions in plain English. Powered by Gemini + MySQL.")

question = st.text_input(
    "Enter your analytical question:",
    placeholder="e.g. What is the total sales amount for customer with customer_index = 1?"
)

if st.button("Run Query"):
    if not question.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating answer..."):
            try:
                # answer, sql = answer_with_retry(question)
                answer, sql = cached_answer(question)


                st.success("Answer")
                st.write(answer)

                with st.expander("Show generated SQL"):
                    st.code(sql, language="sql")
                # answer = answer_with_retry(question)
                # st.success("Answer")
                # st.write(answer)
            except Exception as e:
                st.error("Something went wrong.")
                st.exception(e)
