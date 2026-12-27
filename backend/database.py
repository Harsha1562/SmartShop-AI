import mysql.connector
from dotenv import load_dotenv
import os

# Load database credentials from .env
load_dotenv()

# Connect Python to MySQL
def get_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return connection


# Test the database connection
if __name__ == "__main__":

    try:
        connection = get_connection()

        if connection.is_connected():
            print("MySQL connected successfully!")

        cursor = connection.cursor()

        cursor.execute("SELECT * FROM products")

        products = cursor.fetchall()

        print("\nProducts from database:")

        for product in products:
            print(product)

        cursor.close()
        connection.close()

    except mysql.connector.Error as error:
        print("Database connection error:", error)