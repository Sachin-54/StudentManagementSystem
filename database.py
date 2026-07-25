import mysql.connector
from config import DB_CONFIG


def get_connection():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)

        if connection.is_connected():
            print("✅ Connected Successfully")

        return connection

    except mysql.connector.Error as err:
        print("Database Error:", err)
        return None