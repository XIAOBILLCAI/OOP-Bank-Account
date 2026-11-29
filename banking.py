
from datetime import datetime

class Transaction:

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

    def __init__(self):
        self.transactions = []

    def deposit(self, amount):
        transaction = Transaction(abs(amount))
        self.transactions.append(transaction)

    def withdraw(self, amount):
        transaction = Transaction(-abs(amount))
        self.transactions.append(transaction)

    def get_balance(self):
        return sum(transaction.amount for transaction in self.transactions)
