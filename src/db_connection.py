import os 
from dotenv import load_dotenv
from sqlalchemy import create_engine
from urllib.parse import quote_plus

load_dotenv()

server = os.getenv("SERVER")
database=os.getenv("DATABASE")
driver=os.getenv("DRIVER")

connection_string = (f"DRIVER={{{driver}}};"
                    f"SERVER={server};"
                    f"DATABASE={database};"
                    "Trusted_Connection=yes;"
                    "TrustServerCertificate=yes;"
                    )

connection_url = quote_plus(connection_string)        
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={connection_url}")            