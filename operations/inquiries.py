
from db import get_connection


def check_balance():

    connection = None
    cursor = None

    try:
        account_no = int(input("Enter Account Number: "))

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
        SELECT
            a.account_no,
            a.account_type,
            a.balance,
            c.first_name,
            c.last_name
        FROM Accounts a
        JOIN Customers c
        ON a.customer_id = c.customer_id
        WHERE a.account_no = %s
        """

        cursor.execute(query, (account_no,))

        account = cursor.fetchone()

        if account is None:
            print("Account not found.")
            return

        print("\n========== ACCOUNT DETAILS ==========")

        print("Account Number:", account["account_no"])
        print("Customer Name:",
              account["first_name"],
              account["last_name"])
        print("Account Type:", account["account_type"])
        print("Available Balance:", account["balance"])

        print("=====================================")

    except ValueError:
        print("Invalid account number.")

    except Exception as error:
        print("Error retrieving balance:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


def transaction_history():

    connection = None
    cursor = None

    try:
        account_no = int(input("Enter Account Number: "))

        connection = get_connection()
        cursor = connection.cursor(dictionary=True)

        # Check whether account exists
        cursor.execute(
            """
            SELECT account_no
            FROM Accounts
            WHERE account_no = %s
            """,
            (account_no,)
        )

        account = cursor.fetchone()

        if account is None:
            print("Account not found.")
            return

        # Retrieve transaction history
        query = """
        SELECT
            transaction_id,
            transaction_type,
            amount,
            transaction_date
        FROM BankTransactions
        WHERE account_no = %s
        ORDER BY transaction_date DESC, transaction_id DESC
        """

        cursor.execute(query, (account_no,))

        transactions = cursor.fetchall()

        print("\n========== TRANSACTION HISTORY ==========")

        if not transactions:
            print("No transactions found.")

        else:
            for transaction in transactions:

                print("\nTransaction ID:",
                      transaction["transaction_id"])

                print("Type:",
                      transaction["transaction_type"])

                print("Amount:",
                      transaction["amount"])

                print("Date:",
                      transaction["transaction_date"])

                print("----------------------------------------")

        print("========================================")

    except ValueError:
        print("Invalid account number.")

    except Exception as error:
        print("Error retrieving transaction history:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
