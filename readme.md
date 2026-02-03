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

## Database Design

The system follows a fact–dimension style schema.

### Fact Table

* `sales_orders`

### Dimension Tables

* `customers`
* `products`
* `regions`
* `state_regions`
* `budgets`

### Logical Relationships

* `sales_orders.customer_name_index` → `customers.Customer Index`
* `sales_orders.product_description_index` → `products.Index`
* `sales_orders.delivery_region_index` → `regions.id`
* `regions.state_code` → `state_regions.State Code`
* `products.Product Name` → `budgets.product_name`

These relationships are injected into the LLM prompt to ensure deterministic and accurate SQL generation.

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

### 1. Clone the Repository

```bash
git clone https://github.com/<your-username>/text-to-sql-analytics-engine.git
cd text-to-sql-analytics-engine
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Set Gemini API Key

**Windows (Command Prompt):**

```bat
setx GOOGLE_API_KEY "YOUR_API_KEY"
```

**macOS / Linux:**

```bash
export GOOGLE_API_KEY="YOUR_API_KEY"
```

Restart the terminal after setting the environment variable.

---

### 4. Configure Database Connection

Ensure MySQL is running locally and update the connection string in `app.py` if required:

```python
mysql+pymysql://root:<password>@localhost:3306/text_to_sql
```

---

### 5. Run the Streamlit App

```bash
streamlit run app.py
```

Open the browser at:

```
http://localhost:8501
```

---

## Example Queries

* What is the total sales amount for customer with customer_index = 1?
* Show total sales by customer name
* Which regions have the highest sales?
* What is the sales contribution by product?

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

Text-to-SQL Analytics Engine that converts natural language queries into safe, executable SQL over a live MySQL database using Gemini, featuring schema grounding, relationship-aware joins, self-healing execution, and an interactive Streamlit interface.

---

## License

This project is intended for educational and demonstration purposes.
