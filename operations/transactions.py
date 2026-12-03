
from decimal import Decimal, InvalidOperation

from db import get_connection


def deposit_money():

    connection = None
    cursor = None

    try:
        account_no = int(input("Enter Account Number: "))

        amount = Decimal(input("Enter Deposit Amount: "))

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        connection = get_connection()
        cursor = connection.cursor()

        # Start database transaction
        connection.start_transaction()

        # Lock the account row while processing
        cursor.execute(
            """
            SELECT balance
            FROM Accounts
            WHERE account_no = %s
            FOR UPDATE
            """,
            (account_no,)
        )

        result = cursor.fetchone()

        if result is None:
            connection.rollback()
            print("Account not found.")
            return

        # Update account balance
        cursor.execute(
            """
            UPDATE Accounts
            SET balance = balance + %s
            WHERE account_no = %s
            """,
            (amount, account_no)
        )

        # Record deposit
        cursor.execute(
            """
            INSERT INTO BankTransactions
            (account_no, transaction_type, amount)
            VALUES (%s, %s, %s)
            """,
            (account_no, "Deposit", amount)
        )

        connection.commit()

        print("\nDeposit successful!")
        print("Previous Balance:", result[0])
        print("Deposited Amount:", amount)
        print("New Balance:", result[0] + amount)

    except (ValueError, InvalidOperation):
        print("Invalid input. Enter a valid account number and amount.")

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Deposit failed:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


def withdraw_money():

    connection = None
    cursor = None

    try:
        account_no = int(input("Enter Account Number: "))

        amount = Decimal(input("Enter Withdrawal Amount: "))

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return

        connection = get_connection()
        cursor = connection.cursor()

        # Start database transaction
        connection.start_transaction()

        # Retrieve and lock account balance
        cursor.execute(
            """
            SELECT balance
            FROM Accounts
            WHERE account_no = %s
            FOR UPDATE
            """,
            (account_no,)
        )

        result = cursor.fetchone()

        if result is None:
            connection.rollback()
            print("Account not found.")
            return

        balance = result[0]

        # Check sufficient balance
        if amount > balance:
            connection.rollback()
            print("Insufficient balance.")
            print("Available Balance:", balance)
            return

        # Update account balance
        cursor.execute(
            """
            UPDATE Accounts
            SET balance = balance - %s
            WHERE account_no = %s
            """,
            (amount, account_no)
        )

        # Record withdrawal
        cursor.execute(
            """
            INSERT INTO BankTransactions
            (account_no, transaction_type, amount)
            VALUES (%s, %s, %s)
            """,
            (account_no, "Withdrawal", amount)
        )

        connection.commit()

        print("\nWithdrawal successful!")
        print("Previous Balance:", balance)
        print("Withdrawn Amount:", amount)
        print("New Balance:", balance - amount)

    except (ValueError, InvalidOperation):
        print("Invalid input. Enter a valid account number and amount.")

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Withdrawal failed:", error)

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()
