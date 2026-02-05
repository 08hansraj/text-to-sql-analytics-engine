# ui/streamlit_app.py

import streamlit as st

from db.mysql_db import get_db
from llm.gemini_client import get_llm
from core.qa_engine import answer_question


@st.cache_resource
def cached_db():
    return get_db()


@st.cache_resource
def cached_llm():
    return get_llm()


@st.cache_data(show_spinner=False)
def cached_answer(question: str):
    db = cached_db()
    llm = cached_llm()
    return answer_question(question, db=db, llm=llm)


def run_app():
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
            return

        with st.spinner("Generating answer..."):
            try:
                answer, sql = cached_answer(question)

                st.success("Answer")
                st.write(answer)

                with st.expander("Show generated SQL"):
                    st.code(sql, language="sql")

            except Exception as e:
                st.error("Something went wrong.")
                st.exception(e)