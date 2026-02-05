# config.py


# LLM
GEMINI_MODEL = "models/gemini-flash-latest"
GEMINI_TEMPERATURE = 0


# MySQL connection
MYSQL_URI = "mysql+pymysql://root:12345@localhost:3306/text_to_sql"


# SQL safety
FORBIDDEN_SQL = [
"DROP", "DELETE", "UPDATE", "INSERT",
"ALTER", "TRUNCATE", "CREATE", "REPLACE"
]


# Relationships (keep this high-level, not column dump)
RELATIONSHIPS = """
Logical Relationships:
- sales_orders.customer_name_index joins customers.`Customer Index`
- sales_orders.product_description_index joins products.`Index`
- sales_orders.delivery_region_index joins regions.id
- regions.state_code joins state_regions.`State Code`
- products.`Product Name` joins budgets.product_name
"""