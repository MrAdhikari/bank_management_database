# Bank Management Database

A command-line bank management application built with Python and MySQL. It
supports customer registration, account management, deposits, withdrawals,
balance inquiries, and transaction history.

## Features

- Register customers
- Create Savings or Current accounts
- Deposit and withdraw money
- Check account balances
- View account transaction history
- Delete accounts and their associated customer and transaction records
- Use database constraints and transactions to keep balances and records consistent

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/) for dependency management
- MySQL 8.0 or newer

## Installation

Clone the repository and enter the project directory:

```bash
git clone https://github.com/MrAdhikari/bank_management_database.git
cd bank_management_database
```

Install the dependencies:

```bash
uv sync
```

## Database Configuration

Create a MySQL database for the application, then add a `.env` file in the
project root:

```dotenv
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_NAME=your_database_name
```

The database named by `DB_NAME` must already exist before the setup script is
run. For example, with the MySQL CLI:

```sql
CREATE DATABASE bank_management;
```

Update `DB_NAME=bank_management` in `.env`, then create the tables:

```bash
uv run python setup_db.py
```

The table definitions are stored in [`schema.sql`](schema.sql).

## Run the Application

Start the interactive menu with:

```bash
uv run python main.py
```

The menu provides the following operations:

1. Register Customer
2. Create Bank Account
3. Deposit Money
4. Withdraw Money
5. Check Account Balance
6. View Transaction History
7. Delete Bank Account
8. Exit

## Project Structure

```text
.
├── main.py             # Interactive command-line entry point
├── db.py               # MySQL connection configuration
├── setup_db.py         # Database table setup script
├── schema.sql          # Customers, Accounts, and transactions schema
├── operations/
│   ├── customers.py    # Customer registration
│   ├── accounts.py     # Account creation and deletion
│   ├── transactions.py # Deposits and withdrawals
│   └── inquiries.py    # Balance and transaction history queries
├── pyproject.toml      # Project metadata and dependencies
└── uv.lock             # Locked Python dependencies
```

## Security Notes

- Keep `.env` out of source control. It is excluded by `.gitignore`.
- Use a MySQL account with only the privileges required by this application.
- Do not commit real database usernames or passwords.

## Author

Manish Adhikari