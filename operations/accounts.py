
from decimal import Decimal, InvalidOperation

from db import get_connection


def create_account():

    connection = None
    cursor = None

    try:
        # Collect account information
        customer_id = int(input("Enter Customer ID: "))
        account_no = int(input("Enter Account Number: "))

        account_type = input(
            "Enter Account Type (Savings/Current): "
        ).strip().capitalize()

        opening_balance = Decimal(
            input("Enter Opening Balance: ")
        )

        # Validate inputs
        if account_type not in ("Savings", "Current"):
            print("Invalid account type.")
            return

        if opening_balance < 0:
            print("Opening balance cannot be negative.")
            return

        # Connect to MySQL
        connection = get_connection()
        cursor = connection.cursor()

        # Check whether customer exists
        customer_query = """
        SELECT customer_id
        FROM Customers
        WHERE customer_id = %s
        """

        cursor.execute(customer_query, (customer_id,))
        customer = cursor.fetchone()

        if customer is None:
            print("Customer does not exist.")
            return

        # Check whether account number already exists
        account_query = """
        SELECT account_no
        FROM Accounts
        WHERE account_no = %s
        """

        cursor.execute(account_query, (account_no,))
        existing_account = cursor.fetchone()

        if existing_account:
            print("Account number already exists.")
            return

        # Insert new bank account
        insert_query = """
        INSERT INTO Accounts
        (account_no, customer_id, account_type, balance)
        VALUES (%s, %s, %s, %s)
        """

        values = (
            account_no,
            customer_id,
            account_type,
            opening_balance
        )

        cursor.execute(insert_query, values)

        # Record initial deposit if opening balance is positive
        if opening_balance > 0:
            transaction_query = """
            INSERT INTO BankTransactions
            (account_no, transaction_type, amount)
            VALUES (%s, %s, %s)
            """

            cursor.execute(
                transaction_query,
                (account_no, "Deposit", opening_balance)
            )

        # Commit both operations together
        connection.commit()

        print("\nBank account created successfully!")
        print("Account Number:", account_no)
        print("Customer ID:", customer_id)
        print("Account Type:", account_type)
        print("Opening Balance:", opening_balance)

    except (ValueError, InvalidOperation):
        print("Invalid input. Please enter valid numeric values.")

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Error creating account:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

def delete_account():
    connection = None
    cursor = None

    try:
        account_no = int(input("Enter Account Number: "))

        # Connect to MySQL
        connection = get_connection()
        cursor = connection.cursor()

        # Check whether customer exists
        account_query = """
        SELECT account_no
        FROM Accounts
        WHERE account_no = %s
        """

        cursor.execute(account_query, (account_no,))
        account_exist = cursor.fetchone()

        if account_exist is None:
            print("Account doesn't Exist")
            return

        # Delete the related transactions from BankTransactions
        delete_query_01 = """
        DELETE FROM BankTransactions
        WHERE account_no = %s
        """
        cursor.execute(delete_query_01, (account_no,))


        # Delete the customer associated with the account
        customer_query_01 = """
        SELECT customer_id
        FROM Accounts
        WHERE account_no = %s
        """
        cursor.execute(customer_query_01, (account_no,))
        customer_id_temp = cursor.fetchone()[0]


        # Delete the bank account
        delete_query_02 = """
        DELETE FROM Accounts
        WHERE account_no = %s
        """
        cursor.execute(delete_query_02, (account_no,))

        # Delete the customer associated with the c_id
        customer_query_02 = """
        DELETE FROM Customers
        WHERE customer_id = %s
        """
        cursor.execute(customer_query_02, (customer_id_temp,))
        print(f"The customer_id is: {customer_id_temp}")


        connection.commit()
        print("\nBank account deleted successfully!")

    except (ValueError, InvalidOperation):
        print("Invalid input. Please enter valid numeric values.")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
