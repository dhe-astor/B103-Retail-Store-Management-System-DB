import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            port=3307,
            user="root",
            password="astor2003",
            database="retail_store_db"
        )

        print("Database connected successfully!")
        return connection

    except Error as error:
        print(f"Database connection error: {error}")
        return None