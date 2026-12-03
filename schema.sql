
CREATE TABLE IF NOT EXISTS Customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    phone VARCHAR(15) UNIQUE,
    address VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS Accounts (
    account_no BIGINT PRIMARY KEY,
    customer_id INT NOT NULL,
    account_type VARCHAR(20) NOT NULL,
    balance DECIMAL(12, 2) NOT NULL DEFAULT 0.00,

    CONSTRAINT fk_account_customer
    FOREIGN KEY (customer_id)
    REFERENCES Customers(customer_id),

    CONSTRAINT chk_balance
    CHECK (balance >= 0)
);

CREATE TABLE IF NOT EXISTS BankTransactions (
    transaction_id INT AUTO_INCREMENT PRIMARY KEY,
    account_no BIGINT NOT NULL,
    transaction_type VARCHAR(20) NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    transaction_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_transaction_account
    FOREIGN KEY (account_no)
    REFERENCES Accounts(account_no),

    CONSTRAINT chk_transaction_amount
    CHECK (amount > 0)
);
