# db/mysql_db.py


from langchain_community.utilities import SQLDatabase
from config import MYSQL_URI




def get_db() -> SQLDatabase:
"""Create a SQLDatabase connection."""
return SQLDatabase.from_uri(MYSQL_URI)