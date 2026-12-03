
from db import get_connection


def register_customer():

    connection = None
    cursor = None

    try:
        # Collect customer information
        first_name = input("Enter first name: ").strip()
        last_name = input("Enter last name: ").strip()
        phone = input("Enter phone number: ").strip()
        address = input("Enter address: ").strip()

        # Basic validation
        if not first_name or not last_name:
            print("First name and last name are required.")
            return

        if not phone:
            print("Phone number is required.")
            return

        # Connect to MySQL
        connection = get_connection()
        cursor = connection.cursor()

        # Insert customer into database
        query = """
        INSERT INTO Customers
        (first_name, last_name, phone, address)
        VALUES (%s, %s, %s, %s)
        """

        values = (first_name, last_name, phone, address)

        cursor.execute(query, values)

        # Retrieve automatically generated customer ID
        customer_id = cursor.lastrowid

        # Save changes
        connection.commit()

        print("\nCustomer registered successfully!")
        print("Customer ID:", customer_id)

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Error registering customer:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
