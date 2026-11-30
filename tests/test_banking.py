"""Unit tests for the banking module."""

from datetime import datetime
from decimal import Decimal

from banking import Transaction, Account


def test_transaction_amount():
    """Check that a transaction stores its amount."""
    transaction = Transaction(100)

    assert transaction.amount == 100


def test_transaction_timestamp():
    """Check that a transaction receives a timestamp."""
    transaction = Transaction(100)

    assert transaction.timestamp is not None


def test_transaction_uses_provided_timestamp():
    """Check that a transaction uses the supplied timestamp."""
    expected_timestamp = datetime(2020, 1, 1)
    transaction = Transaction(100, expected_timestamp)

    assert transaction.timestamp == expected_timestamp


def test_transaction_accepts_decimal_amount():
    """Check that a transaction accepts a Decimal amount."""
    transaction = Transaction(Decimal("25.50"))

    assert transaction.amount == Decimal("25.50")


def test_transaction_accepts_float_amount():
    """Check that a transaction accepts a flot amount."""
    transaction = Transaction(25.50)

    assert transaction.amount == 25.50


def test_transaction_repr():
    """Check the representation of a transaction."""
    expected_timestamp = datetime(2020, 1, 1)
    transaction = Transaction(100, expected_timestamp)
    expected = (
        f"Transaction(amount=100, timestamp={expected_timestamp!r})"
    )

    assert repr(transaction) == expected


def test_transaction_str():
    """Check the string format of a positive transaction."""
    expected_timestamp = datetime(2020, 1, 1)
    transaction = Transaction(1234.56, expected_timestamp)

    assert str(transaction) == "2020-01-01: +$1,234.56"


def test_transaction_str_negative_amount():
    """Check the string format of a negative transaction."""
    expected_timestamp = datetime(2020, 1, 1)
    transaction = Transaction(-17.25, expected_timestamp)

    assert str(transaction) == "2020-01-01: -$17.25"


def test_account_starts_with_empty_transactions():
    """Check that a new account has no transactions."""
    account = Account()

    assert not account.transactions

def test_account_deposit():
    """Check that depositing creates a positive transaction."""
    account = Account()
    account.deposit(100)

    assert len(account.transactions) == 1
    assert account.transactions[0].amount == 100


def test_account_withdraw():
    """Check that withdrawing creates a negative transaction."""
    account = Account()
    account.withdraw(25)

    assert len(account.transactions) == 1
    assert account.transactions[0].amount == -25

def test_account_get_balance_empty():
    """Check that a new account has a zero balance."""
    account = Account()

    assert account.get_balance() == 0


def test_account_get_balance_with_transactions():
    """Check that the balance reflects all transactions."""
    account = Account()
    account.deposit(100)
    account.withdraw(25)
    account.deposit(50)

    assert account.get_balance() == 125
