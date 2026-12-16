import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

def get_connection():
    try:
        connection = psycopg2.connect(DATABASE_URL)
        print("connection established")
        return connection
    
    except psycopg2.Error as e:
        print(f"Databse connection failed:{e}")
        return None

