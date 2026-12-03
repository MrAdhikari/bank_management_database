
from operations.customers import register_customer
from operations.accounts import create_account
from operations.transactions import deposit_money, withdraw_money
from operations.inquiries import check_balance, transaction_history


def main():
    while True:
        print("\n" + "=" * 42)
        print("          BANK MANAGEMENT SYSTEM")
        print("=" * 42)
        print("1. Register Customer")
        print("2. Create Bank Account")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Check Account Balance")
        print("6. View Transaction History")
        print("7. Exit")
        print("=" * 42)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            register_customer()

        elif choice == "2":
            create_account()

        elif choice == "3":
            deposit_money()

        elif choice == "4":
            withdraw_money()

        elif choice == "5":
            check_balance()

        elif choice == "6":
            transaction_history()

        elif choice == "7":
            print("\nThank you for using the Bank Management System.")
            print("Goodbye!")
            break

        else:
            print("\nInvalid choice. Please select a number from 1 to 7.")

        if choice in {"1", "2", "3", "4", "5", "6"}:
            input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()
