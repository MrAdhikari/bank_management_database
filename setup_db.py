
from curses import error

from db import get_connection


def create_tables():

    connection = None
    cursor = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        with open("schema.sql", "r") as file:
            sql_script = file.read()

        statements = sql_script.split(";")

        for statement in statements:
            if statement.strip():
                cursor.execute(statement)

        print("Database tables created successfully!")

        for statement in statements:
            if statement.strip():
                cursor.execute(statement)

        print("All database tables created successfully!")

    except Exception as error:
        print("Error:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    create_tables()
