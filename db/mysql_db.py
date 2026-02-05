# db/mysql_db.py


from langchain_community.utilities import SQLDatabase
from config import MYSQL_URI



# Create a SQLDatabase connection.
def get_db() -> SQLDatabase: 
    return SQLDatabase.from_uri(MYSQL_URI)
