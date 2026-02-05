# Text-to-SQL Analytics Engine

A schema-aware Text-to-SQL analytics engine that enables users to query a MySQL database using natural language. The system uses a Transformer-based Large Language Model (Google Gemini) to generate safe, executable SQL queries grounded in live database schema and logical relationships, and returns clear natural language answers.

This project emphasizes **reliability, safety, and explainability**, going beyond prompt-only SQL generation.

---

## Key Features

* Natural language to SQL generation using Google Gemini
* Dynamic schema grounding using live database metadata
* Explicit modeling of logical PK–FK relationships for accurate joins
* Read-only SQL safety enforcement (SELECT-only queries)
* Self-healing query execution with automatic SQL correction
* Natural language explanation of query results
* Interactive Streamlit-based user interface
* Response-level caching to reduce redundant LLM and database calls

---

## System Architecture

```
User Question
     ↓
LLM-based SQL Generator (Gemini)
     ↓
SQL Sanitization & Safety Checks
     ↓
MySQL Database Execution
     ↓
Query Result
     ↓
LLM-based Result Explanation
     ↓
Natural Language Answer (Streamlit UI)
```

---

## Project Structure

The codebase follows a modular structure to keep the UI, prompts, SQL logic, database connection, and LLM client cleanly separated.

```
text_to_sql_engine/
│
├── app.py                     # Streamlit entry point
├── config.py                  # Model, DB, and safety configuration
├── requirements.txt
├── README.md
│
├── db/
│   ├── __init__.py
│   └── mysql_db.py            # MySQL connection (LangChain SQLDatabase)
│
├── llm/
│   ├── __init__.py
│   └── gemini_client.py       # Gemini LLM client
│
├── prompts/
│   ├── __init__.py
│   └── templates.py           # SQL generation, SQL fix, and answer prompts
│
├── core/
│   ├── __init__.py
│   ├── sql_cleaner.py         # Removes code fences and cleans SQL
│   ├── sql_safety.py          # SELECT-only enforcement
│   ├── sql_generation.py      # Schema-grounded SQL generation chain
│   ├── sql_execution.py       # Safe execution + retry + SQL auto-fix
│   └── qa_engine.py           # End-to-end question → answer pipeline
│
└── ui/
    ├── __init__.py
    └── streamlit_app.py       # Streamlit UI + caching
```

> Note: Python may generate `__pycache__/` folders automatically during execution. These should be ignored in Git.

---

## Database Design
Dataset is not included in this repository.

The system follows a fact–dimension style schema.



The table relationships are injected into the LLM prompt to ensure deterministic and accurate SQL generation.

---

## Tech Stack

* Python
* Streamlit
* Google Gemini (LLM API)
* LangChain
* MySQL
* SQLAlchemy
* PyMySQL

---

## How to Run the Project

### 1) Clone the Repository

```bash
git clone https://github.com/<your-username>/text-to-sql-analytics-engine.git
cd text-to-sql-analytics-engine
```

---

### 2) Create and Activate Virtual Environment (Recommended)

Recommended Python version: **3.10 or 3.11**

**Windows (PowerShell):**

```powershell
python -m venv venv
venv\Scripts\activate
```

---

### 3) Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4) Set Gemini API Key

**Windows (PowerShell):**

```powershell
setx GOOGLE_API_KEY "YOUR_API_KEY"
```

**macOS / Linux:**

```bash
export GOOGLE_API_KEY="YOUR_API_KEY"
```

Restart the terminal after setting the environment variable.

---

### 5) Configure Database Connection

Ensure MySQL is running locally and update the connection string in `config.py` if required:

```python
mysql+pymysql://root:<password>@localhost:3306/text_to_sql
```

---

### 6) Run the Streamlit App

Always run Streamlit using `python -m` to avoid environment conflicts.

```bash
python -m streamlit run app.py
```

Open the browser at:

```
http://localhost:8501
```

---

## Design Highlights

* **Schema-Aware SQL Generation**: Queries are grounded in live schema metadata to reduce hallucinations.
* **Relationship-Guided Joins**: Logical PK–FK mappings ensure correct multi-table joins.
* **Self-Healing Execution**: SQL errors are automatically corrected using the LLM.
* **SQL Safety**: Only SELECT queries are allowed; destructive operations are blocked.
* **Caching**: Repeated questions reuse cached results to minimize API usage.

---

## Limitations & Future Enhancements

* Add FastAPI backend for production deployment
* Support multiple database backends
* Add authentication and user-level query history
* Introduce visual analytics and charts
* Implement TTL-based caching and rate limiting

---

## Resume Summary (Project)

A Text-to-SQL Analytics Engine that converts natural language questions into safe, executable SQL over a live MySQL database using Gemini, featuring schema grounding, relationship-aware joins, self-healing execution, and an interactive Streamlit interface.

---

## License

This project is intended for educational and demonstration purposes.
