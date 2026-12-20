import mysql.connector
from dotenv import load_dotenv
from pathlib import Path
import os

# Load environment variables from project root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def get_connection():

    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "ai_resume_analyzer"),
    )

    return connection


def test_connection():

    try:
        connection = get_connection()

        if connection.is_connected():
            print("MySQL Database Connected Successfully!")

        connection.close()

    except mysql.connector.Error as error:
        print("MySQL Connection Error:", error)


if __name__ == "__main__":
    test_connection()
