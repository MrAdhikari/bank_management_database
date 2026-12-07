


from db import get_connection

connection = None

try:
    connection = get_connection()

    if connection.is_connected():
        print("Connected successfully to MySQL!")
        print("Database:", connection.database)

except Exception as error:
    print("Database connection failed:", error)

finally:
    if connection and connection.is_connected():
        connection.close()
        print("Connection closed.")
