"""Classes for managing bank transactions and accounts."""

from datetime import datetime


class Transaction:
    """Represent a financial transaction."""

    def __init__(self, amount, timestamp=None):
        self.amount = amount

        if timestamp is None:
            self.timestamp = datetime.now()
        else:
            self.timestamp = timestamp

    def __repr__(self):
        return (
            f"Transaction(amount={self.amount!r}, "
            f"timestamp={self.timestamp!r})"
        )

    def __str__(self):
        sign = "+" if self.amount >= 0 else "-"
        return (
            f"{self.timestamp:%Y-%m-%d}: "
            f"{sign}${abs(self.amount):,.2f}"
        )

class Account:
    """Represent a bank account and its transactions."""

    def __init__(self):
        self.transactions = []

    def deposit(self, amount):
        """Deposit money into the account."""
        transaction = Transaction(abs(amount))
        self.transactions.append(transaction)

    def withdraw(self, amount):
        """Withdraw money from the account."""
        transaction = Transaction(-abs(amount))
        self.transactions.append(transaction)

    def get_balance(self):
        """Calculate and return the account balance."""
        return sum(transaction.amount for transaction in self.transactions)
