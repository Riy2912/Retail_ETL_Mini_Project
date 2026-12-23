from db_connection import engine
from sqlalchemy import text
try:
    with engine.connect() as connection:
        result=connection.execute(text("SELECT @@VERSION"))
        print("SQL Server connection successful!")
        print(result.fetchone()[0])
except Exception as e:
    print("Connection failed: ",e)    